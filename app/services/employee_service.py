import os
import uuid
import random
import string
from typing import Optional, List
from datetime import datetime

from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.employee import (
    EmployeeProfile,
    EmployeePersonalInformation,
    EmployeeIdentification,
    GuardPermit,
    EmployeeRegistrationStatus,
    EmployeeDocument,
    GuardUserFirearm,
    GuardFirearm,
    GuardSkill,
    GuardUserSkill,
)
from app.models.configuration import Country
from app.schemas.employee import (
    EmployeePersonalDetailsUpdate,
    GuardIdentificationUpdate,
    GuardPermitUpdate,
    GuardSkillsUpdate,
)
from app.services.verification_service import VerificationService


class EmployeeService:
    """Employee registration service"""

    @staticmethod
    def generate_reference() -> str:
        timestamp = datetime.now().strftime("%Y%m%d")
        rand = ''.join(random.choices(string.digits, k=4))
        return f"GRD-{timestamp}-{rand}"

    @staticmethod
    def get_or_create_profile(db: Session, user_id: str) -> EmployeeProfile:
        profile = db.query(EmployeeProfile).filter(
            EmployeeProfile.user_id == user_id
        ).first()

        if not profile:
            ref = EmployeeService.generate_reference()
            profile = EmployeeProfile(
                id=str(uuid.uuid4()),
                user_id=user_id,
                employee_reference=ref,
                registration_status=EmployeeRegistrationStatus.DRAFT,
                verification_status="pending",
                payment_status="pending",
                profile_completion_percent=0,
            )
            db.add(profile)
            db.commit()
            db.refresh(profile)

        return profile

    @staticmethod
    def save_personal_details(
        db: Session,
        user_id: str,
        data: EmployeePersonalDetailsUpdate,
    ) -> EmployeeProfile:
        profile = EmployeeService.get_or_create_profile(db, user_id)

        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        personal_info = db.query(EmployeePersonalInformation).filter(
            EmployeePersonalInformation.employee_id == profile.id
        ).first()

        if not personal_info:
            personal_info = EmployeePersonalInformation(
                id=str(uuid.uuid4()),
                employee_id=profile.id,
                full_name=data.full_name,
                gender=data.gender,
                date_of_birth=data.date_of_birth,
                phone=data.phone,
                email=data.email,
                country_id=data.country_id,
                region_name=data.region_name,
                physical_address=data.physical_address,
                profile_photo_document_id=data.profile_photo_document_id,
                years_of_experience=data.years_of_experience,
            )
            db.add(personal_info)
        else:
            personal_info.full_name = data.full_name
            personal_info.gender = data.gender
            personal_info.date_of_birth = data.date_of_birth
            personal_info.phone = data.phone
            personal_info.email = data.email
            personal_info.country_id = data.country_id
            personal_info.region_name = data.region_name
            personal_info.physical_address = data.physical_address
            personal_info.profile_photo_document_id = data.profile_photo_document_id
            personal_info.years_of_experience = data.years_of_experience

        profile.profile_completion_percent = EmployeeService.calculate_completion(
            profile.id, db
        )

        db.commit()
        db.refresh(profile)
        return profile

    @staticmethod
    def save_identification(
        db: Session,
        user_id: str,
        data: GuardIdentificationUpdate,
    ) -> EmployeeProfile:
        profile = EmployeeService.get_or_create_profile(db, user_id)
        id_number = data.id_number.strip()
        if not id_number:
            raise HTTPException(400, "ID number cannot be empty")

        existing = db.query(EmployeeIdentification).filter(
            EmployeeIdentification.id_number == id_number,
            EmployeeIdentification.employee_id != profile.id,
        ).first()
        if existing:
            raise HTTPException(400, "ID number already registered")

        identification = db.query(EmployeeIdentification).filter(
            EmployeeIdentification.employee_id == profile.id
        ).first()

        if not identification:
            identification = EmployeeIdentification(
                id=str(uuid.uuid4()),
                employee_id=profile.id,
                id_type=data.id_type,
                id_number=id_number,
                id_front_image=data.id_front_image,
            )
            db.add(identification)
        else:
            identification.id_type = data.id_type
            identification.id_number = id_number
            if data.id_front_image is not None:
                identification.id_front_image = data.id_front_image

        profile.profile_completion_percent = EmployeeService.calculate_completion(
            profile.id, db
        )

        db.commit()
        db.refresh(profile)

        verification_types = ["nida_number"]
        if data.id_front_image:
            verification_types.append("id_front_image")
        for document_type in verification_types:
            try:
                VerificationService.upsert(
                    db, user_id, "EMPLOYEE", document_type
                )
            except Exception as e:
                print(f"Verification upsert failed ({document_type}): {e}")

        return profile

    @staticmethod
    def save_documents(
        db: Session,
        user_id: str,
        cv_file: Optional[str],
        academic_certs: List[str],
        trade_certs: List[str],
    ) -> EmployeeProfile:
        profile = EmployeeService.get_or_create_profile(db, user_id)

        db.query(EmployeeDocument).filter(
            EmployeeDocument.employee_id == profile.id
        ).delete()

        def add_document(file_path: str, doc_type: str, file_name: str = None):
            if file_path and file_path.strip():
                doc = EmployeeDocument(
                    id=str(uuid.uuid4()),
                    employee_id=profile.id,
                    document_type_code=doc_type,
                    file_path=file_path,
                    file_name=file_name or os.path.basename(file_path),
                    verified_status="pending",
                )
                db.add(doc)

        if cv_file:
            add_document(cv_file, "cv")

        for cert in academic_certs:
            if cert and cert.strip():
                add_document(cert, "academic_certificate")

        for cert in trade_certs:
            if cert and cert.strip():
                add_document(cert, "trade_certificate")

        profile.profile_completion_percent = EmployeeService.calculate_completion(
            profile.id, db
        )

        db.commit()
        db.refresh(profile)

        # 🔔 Track uploaded documents for admin verification
        try:
            if cv_file and cv_file.strip():
                VerificationService.upsert(db, user_id, "EMPLOYEE", "cv")
            if any(c and c.strip() for c in academic_certs):
                VerificationService.upsert(
                    db, user_id, "EMPLOYEE", "academic_certificate"
                )
            if any(c and c.strip() for c in trade_certs):
                VerificationService.upsert(
                    db, user_id, "EMPLOYEE", "trade_certificate"
                )
        except Exception as e:
            print(f"⚠️ Verification upsert failed (documents): {e}")

        # 🔔 Auto-transition DRAFT → SUBMITTED once all required data is present
        try:
            if (
                profile.registration_status == EmployeeRegistrationStatus.DRAFT
                and EmployeeService._check_required_complete(profile.id, db)
            ):
                profile.registration_status = EmployeeRegistrationStatus.SUBMITTED
                profile.profile_completion_percent = EmployeeService.calculate_completion(
                    profile.id, db
                )
                db.commit()
                db.refresh(profile)
        except Exception as e:
            print(f"⚠️ Auto-submit failed: {e}")

        return profile

    # =====================================================================
    # Completion model (out of 100):
    #   20  – account created
    #   50  – required info complete + submitted
    #   80  – payment completed
    #   100 – admin approved
    # =====================================================================
    @staticmethod
    def _check_required_complete(profile_id: str, db: Session) -> bool:
        """
        True if all wizard-required fields are present.
        Mirrors the Flutter wizard's step 1 + step 3 + step 4 enforcement.
        """
        personal_info = db.query(EmployeePersonalInformation).filter(
            EmployeePersonalInformation.employee_id == profile_id
        ).first()
        permit_info = db.query(GuardPermit).filter(
            GuardPermit.employee_id == profile_id
        ).first()
        personal_ok = personal_info and all([
            personal_info.full_name,
            personal_info.gender,
            personal_info.date_of_birth,
            personal_info.phone,
            personal_info.email,
            personal_info.country_id,
            personal_info.region_name,
            personal_info.physical_address,
        ])

        permit_ok = permit_info and (
            not permit_info.has_permit
            or bool(permit_info.permit_number and permit_info.permit_number.strip())
        )

        return bool(personal_ok and permit_ok)

    @staticmethod
    def save_permit(
        db: Session,
        user_id: str,
        data: GuardPermitUpdate,
    ) -> EmployeeProfile:
        profile = EmployeeService.get_or_create_profile(db, user_id)
        verification_user_id = profile.user_id
        permit_info = db.query(GuardPermit).filter(
            GuardPermit.employee_id == profile.id
        ).first()
        permit_number = (
            data.permit_number.strip()
            if data.has_permit and data.permit_number
            else None
        )

        if permit_number:
            existing = db.query(GuardPermit).filter(
                GuardPermit.permit_number == permit_number,
                GuardPermit.employee_id != profile.id,
            ).first()
            if existing:
                raise HTTPException(400, "Permit number already registered")

        if permit_info is None:
            permit_info = GuardPermit(
                id=str(uuid.uuid4()),
                employee_id=profile.id,
                has_permit=data.has_permit,
                permit_number=permit_number,
                permit_image=data.permit_image,
                permit_expiry_date=data.permit_expiry_date,
            )
            db.add(permit_info)
        else:
            permit_info.has_permit = data.has_permit
            permit_info.permit_number = permit_number
            permit_info.permit_image = data.permit_image
            permit_info.permit_expiry_date = data.permit_expiry_date

        firearm_ids = list(dict.fromkeys(data.firearm_ids))
        db.query(GuardUserFirearm).filter(
            GuardUserFirearm.employee_id == profile.id
        ).delete(synchronize_session=False)
        db.add_all(
            [
                GuardUserFirearm(
                    id=str(uuid.uuid4()),
                    employee_id=profile.id,
                    firearm_id=firearm_id,
                )
                for firearm_id in firearm_ids
            ]
        )
        EmployeeService._sync_firearm_skills(db, profile.id)

        profile.profile_completion_percent = EmployeeService.calculate_completion(
            profile.id, db
        )
        db.commit()
        db.refresh(profile)

        verification_types = []
        if permit_number:
            verification_types.append("permit_number")
        if data.permit_image and data.permit_image.strip():
            verification_types.append("permit_image")
        if data.permit_expiry_date is not None:
            verification_types.append("permit_expiry_date")
        if firearm_ids:
            verification_types.append("firearms")
        for document_type in verification_types:
            VerificationService.upsert(
                db, verification_user_id, "EMPLOYEE", document_type
            )

        return profile

    @staticmethod
    def save_skills(
        db: Session,
        user_id: str,
        data: GuardSkillsUpdate,
    ) -> EmployeeProfile:
        unique_skill_ids = list(
            dict.fromkeys(skill_id for skill_id in data.skill_ids if skill_id)
        )
        profile = EmployeeService.get_or_create_profile(db, user_id)

        db.query(GuardUserSkill).filter(
            GuardUserSkill.employee_id == profile.id
        ).delete(synchronize_session=False)
        db.add_all(
            [
                GuardUserSkill(
                    id=str(uuid.uuid4()),
                    employee_id=profile.id,
                    skill_id=skill_id,
                )
                for skill_id in unique_skill_ids
            ]
        )
        EmployeeService._sync_firearm_skills(db, profile.id)
        db.commit()
        db.refresh(profile)
        return profile

    @staticmethod
    def _sync_firearm_skills(db: Session, employee_id: str) -> None:
        firearm_names = [
            name for (name,) in db.query(GuardFirearm.name).all()
        ]
        firearm_skill_ids = (
            [
                skill_id
                for (skill_id,) in db.query(GuardSkill.id).filter(
                    GuardSkill.name.in_(firearm_names)
                ).all()
            ]
            if firearm_names
            else []
        )

        if firearm_skill_ids:
            db.query(GuardUserSkill).filter(
                GuardUserSkill.employee_id == employee_id,
                GuardUserSkill.skill_id.in_(firearm_skill_ids),
            ).delete(synchronize_session=False)

        selected_firearms = db.query(GuardFirearm).join(
            GuardUserFirearm,
            GuardUserFirearm.firearm_id == GuardFirearm.id,
        ).filter(
            GuardUserFirearm.employee_id == employee_id
        ).all()

        synced_skill_ids = set()
        for firearm in selected_firearms:
            skill = db.query(GuardSkill).filter(
                GuardSkill.name == firearm.name
            ).first()
            if skill is None:
                skill = GuardSkill(
                    id=str(uuid.uuid4()),
                    name=firearm.name,
                    category="Firearms",
                    is_active=True,
                )
                db.add(skill)

            if skill.id not in synced_skill_ids:
                db.add(
                    GuardUserSkill(
                        id=str(uuid.uuid4()),
                        employee_id=employee_id,
                        skill_id=skill.id,
                    )
                )
                synced_skill_ids.add(skill.id)

    @staticmethod
    def calculate_completion(profile_id: str, db: Session) -> float:
        profile = db.query(EmployeeProfile).filter(
            EmployeeProfile.id == profile_id
        ).first()
        if not profile:
            return 0.0

        # ---- Tier 1: account exists ----
        percent = 20

        # ---- Tier 2: required data complete + submitted ----
        data_complete = EmployeeService._check_required_complete(profile_id, db)
        is_submitted = (
            profile.registration_status != EmployeeRegistrationStatus.DRAFT
        )
        if data_complete and is_submitted:
            percent = 50

        # ---- Tier 3: payment completed ----
        paid_values = {"completed", "paid", "success", "successful"}
        if (
            profile.payment_status
            and profile.payment_status.lower() in paid_values
        ):
            percent = 80

        # ---- Tier 4: admin approved ----
        if (
            profile.registration_status
            == EmployeeRegistrationStatus.APPROVED
        ):
            percent = 100

        return percent

    @staticmethod
    def get_profile(db: Session, user_id: str) -> dict:
        profile = db.query(EmployeeProfile).filter(
            EmployeeProfile.user_id == user_id
        ).first()

        if not profile:
            return None

        user = db.query(User).filter(User.id == user_id).first()

        personal_info = db.query(EmployeePersonalInformation).filter(
            EmployeePersonalInformation.employee_id == profile.id
        ).first()

        identification = db.query(EmployeeIdentification).filter(
            EmployeeIdentification.employee_id == profile.id
        ).first()

        permit_info = db.query(GuardPermit).filter(
            GuardPermit.employee_id == profile.id
        ).first()

        firearm_rows = (
            db.query(GuardFirearm.name)
            .join(
                GuardUserFirearm,
                GuardUserFirearm.firearm_id == GuardFirearm.id,
            )
            .filter(GuardUserFirearm.employee_id == profile.id)
            .all()
        )
        firearms = [row[0] for row in firearm_rows]

        skill_rows = (
            db.query(GuardSkill.name)
            .join(GuardUserSkill, GuardUserSkill.skill_id == GuardSkill.id)
            .filter(GuardUserSkill.employee_id == profile.id)
            .all()
        )
        skills = [row[0] for row in skill_rows]

        documents = db.query(EmployeeDocument).filter(
            EmployeeDocument.employee_id == profile.id
        ).all()

        country_name = None
        if personal_info and personal_info.country_id:
            country = db.query(Country).filter(
                Country.id == personal_info.country_id
            ).first()
            if country:
                country_name = country.name

        result = {
            "id": profile.id,
            "user_id": profile.user_id,
            "employee_reference": profile.employee_reference,
            "registration_status": profile.registration_status.value,
            "verification_status": profile.verification_status,
            "payment_status": profile.payment_status,
            "profile_completion_percent": float(profile.profile_completion_percent),
            "created_at": profile.created_at,
            "updated_at": profile.updated_at,
            "user": {
                "email": user.email if user else None,
                "phone": user.phone if user else None,
            },
            "personal_info": {
                "id": personal_info.id if personal_info else None,
                "full_name": personal_info.full_name if personal_info else None,
                "gender": personal_info.gender if personal_info else None,
                "date_of_birth": personal_info.date_of_birth if personal_info else None,
                "phone": personal_info.phone if personal_info else (user.phone if user else None),
                "email": personal_info.email if personal_info else (user.email if user else None),
                "country_id": personal_info.country_id if personal_info else None,
                "country_name": country_name,
                "region_name": personal_info.region_name if personal_info else None,
                "physical_address": personal_info.physical_address if personal_info else None,
                "profile_photo_document_id": (
                    personal_info.profile_photo_document_id if personal_info else None
                ),
                "years_of_experience": (
                    personal_info.years_of_experience if personal_info else 0
                ),
            } if personal_info else None,
            "identification": {
                "id": identification.id if identification else None,
                "employee_id": identification.employee_id if identification else None,
                "id_type": identification.id_type if identification else None,
                "id_number": identification.id_number if identification else None,
                "id_front_image": identification.id_front_image if identification else None,
                "created_at": identification.created_at if identification else None,
                "updated_at": identification.updated_at if identification else None,
            } if identification else None,
            "permit_info": {
                "id": permit_info.id if permit_info else None,
                "employee_id": permit_info.employee_id if permit_info else None,
                "has_permit": permit_info.has_permit if permit_info else None,
                "permit_number": permit_info.permit_number if permit_info else None,
                "permit_image": permit_info.permit_image if permit_info else None,
                "permit_expiry_date": (
                    permit_info.permit_expiry_date if permit_info else None
                ),
                "firearms": firearms,
                "created_at": permit_info.created_at if permit_info else None,
                "updated_at": permit_info.updated_at if permit_info else None,
            } if permit_info else None,
            "skills": skills,
            "documents": [
                {
                    "id": d.id,
                    "document_type_code": d.document_type_code,
                    "file_path": d.file_path,
                    "file_name": d.file_name,
                    "uploaded_at": d.uploaded_at,
                    "verified_status": d.verified_status,
                }
                for d in documents
            ],
        }

        return result