from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy.sql import func
from fastapi import HTTPException, status
from decimal import Decimal
from typing import Optional, Dict, Any
import uuid

from app.models.employer import (
    EmployerProfile,
    EmployerCompanyProfile,
    EmployerIndividualProfile
)
from app.models.user import User
from app.models.configuration import Country
from app.services.verification_service import VerificationService


class EmployerService:
    """Business logic for employer registration wizard."""

    @staticmethod
    def create_profile(
        db: Session,
        user_id: str,
        employer_type: str  # 'COMPANY' or 'INDIVIDUAL'
    ) -> str:
        existing = db.query(EmployerProfile).filter(
            EmployerProfile.user_id == user_id
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Employer profile already exists for this user"
            )

        if employer_type not in ['COMPANY', 'INDIVIDUAL']:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="employer_type must be 'COMPANY' or 'INDIVIDUAL'"
            )

        ref = f"EMP-{uuid.uuid4().hex[:8].upper()}"

        profile = EmployerProfile(
            user_id=user_id,
            employer_type=employer_type,
            employer_reference=ref,
            registration_status='APPROVED',
            profile_completion_percent=0.0,
            payment_status='pending',
            terms_accepted=False,
            privacy_accepted=False
        )
        db.add(profile)
        db.commit()
        db.refresh(profile)

        return profile.id

    @staticmethod
    def get_or_create_profile(
        db: Session,
        user_id: str,
        employer_type: Optional[str] = None
    ) -> EmployerProfile:
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.user_id == user_id
        ).first()

        if not profile:
            if not employer_type:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="No profile found. Please provide employer_type to create one."
                )
            profile_id = EmployerService.create_profile(db, user_id, employer_type)
            profile = db.query(EmployerProfile).filter(
                EmployerProfile.id == profile_id
            ).first()

        return profile

    @staticmethod
    def update_company_details(
        db: Session,
        profile_id: str,
        data: Dict[str, Any]
    ) -> EmployerCompanyProfile:
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.id == profile_id
        ).first()
        if not profile:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Employer profile not found")
        if profile.employer_type != 'COMPANY':
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "This profile is not registered as a company")

        company_profile = db.query(EmployerCompanyProfile).filter(
            EmployerCompanyProfile.employer_id == profile_id
        ).first()

        if company_profile:
            for key, value in data.items():
                if hasattr(company_profile, key) and value is not None:
                    setattr(company_profile, key, value)
        else:
            data_with_fk = data.copy()
            data_with_fk['employer_id'] = profile_id
            company_profile = EmployerCompanyProfile(**data_with_fk)
            db.add(company_profile)

        db.commit()
        db.refresh(company_profile)

        EmployerService._recalculate_completion(db, profile_id)

        # 🔽 Verification hook: upsert business_license if uploaded
        try:
            if (
                company_profile.business_license_document_id
                and company_profile.business_license_document_id.strip()
            ):
                VerificationService.upsert(
                    db,
                    user_id=profile.user_id,
                    role="EMPLOYER",
                    document_type="business_license",
                )
        except Exception as e:
            print(f"⚠️ Verification hook failed (company business_license): {e}")

        return company_profile

    @staticmethod
    def update_individual_details(
        db: Session,
        profile_id: str,
        data: Dict[str, Any]
    ) -> EmployerIndividualProfile:
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.id == profile_id
        ).first()
        if not profile:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Employer profile not found")
        if profile.employer_type != 'INDIVIDUAL':
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "This profile is not registered as an individual")

        individual_profile = db.query(EmployerIndividualProfile).filter(
            EmployerIndividualProfile.employer_id == profile_id
        ).first()

        if individual_profile:
            for key, value in data.items():
                if hasattr(individual_profile, key) and value is not None:
                    setattr(individual_profile, key, value)
        else:
            data_with_fk = data.copy()
            data_with_fk['employer_id'] = profile_id
            individual_profile = EmployerIndividualProfile(**data_with_fk)
            db.add(individual_profile)

        db.commit()
        db.refresh(individual_profile)

        EmployerService._recalculate_completion(db, profile_id)

        # 🔽 Verification hook: upsert nida_number if provided
        try:
            if (
                individual_profile.nida_number
                and individual_profile.nida_number.strip()
            ):
                VerificationService.upsert(
                    db,
                    user_id=profile.user_id,
                    role="EMPLOYER",
                    document_type="nida_number",
                )
        except Exception as e:
            print(f"⚠️ Verification hook failed (individual nida_number): {e}")

        return individual_profile

    # =====================================================================
    # Completion model (out of 100):
    #   20  – account created
    #   50  – required info complete + submitted
    #   80  – payment completed
    #   100 – admin verified
    # =====================================================================
    @staticmethod
    def _check_required_complete(db: Session, profile_id: str) -> bool:
        """
        True if all wizard-required fields are present.
        Mirrors the Flutter wizard's step 2 + step 3 enforcement.
        """
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.id == profile_id
        ).first()
        if not profile:
            return False

        if profile.employer_type == 'COMPANY':
            company = db.query(EmployerCompanyProfile).filter(
                EmployerCompanyProfile.employer_id == profile_id
            ).first()
            if not company:
                return False
            return all([
                company.company_name,
                company.contact_person_name,
                company.contact_person_position,
                company.phone,
                company.email,
                company.address,
                company.country_id,
                company.region_name,
                company.business_license_document_id,
            ])
        else:
            individual = db.query(EmployerIndividualProfile).filter(
                EmployerIndividualProfile.employer_id == profile_id
            ).first()
            if not individual:
                return False
            return all([
                individual.full_name,
                individual.phone,
                individual.email,
                individual.address,
                individual.country_id,
                individual.region_name,
            ])

    @staticmethod
    def _recalculate_completion(db: Session, profile_id: str) -> Decimal:
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.id == profile_id
        ).first()
        if not profile:
            return Decimal('0.0')

        # ---- Tier 1: account exists ----
        percent = 20

        # ---- Tier 2: required data complete + submitted ----
        data_complete = EmployerService._check_required_complete(db, profile_id)
        is_submitted = profile.submitted_at is not None
        if data_complete and is_submitted:
            percent = 50

        # ---- Tier 3: payment completed ----
        paid_values = {"completed", "paid", "success", "successful"}
        if (
            profile.payment_status
            and profile.payment_status.lower() in paid_values
        ):
            percent = 80

        # ---- Tier 4: admin verified ----
        if (
            profile.verification_status
            and profile.verification_status.upper() == 'VERIFIED'
        ):
            percent = 100

        profile.profile_completion_percent = Decimal(str(percent))
        db.commit()

        return profile.profile_completion_percent

    @staticmethod
    def get_registration_status(
        db: Session,
        user_id: str
    ) -> Dict[str, Any]:
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.user_id == user_id
        ).first()

        if not profile:
            return {
                "is_complete": False,
                "profile_completion_percent": 0.0,
                "registration_status": "not_started",
                "wizard_step": 1
            }

        percent = float(profile.profile_completion_percent)

        if percent < 20:
            step = 1
        elif percent < 40:
            step = 2
        elif percent < 60:
            step = 3
        elif percent < 80:
            step = 4
        else:
            step = 5

        is_complete = profile.submitted_at is not None
        if is_complete:
            step = 6

        return {
            "is_complete": is_complete,
            "profile_completion_percent": percent,
            "registration_status": profile.registration_status,
            "wizard_step": step
        }

    @staticmethod
    def get_full_profile(
        db: Session,
        user_id: str
    ) -> Dict[str, Any]:
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.user_id == user_id
        ).first()

        if not profile:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Employer profile not found")

        result = {
            "id": profile.id,
            "user_id": profile.user_id,
            "employer_type": profile.employer_type,
            "registration_status": profile.registration_status,
            "profile_completion_percent": float(profile.profile_completion_percent),
            "payment_status": profile.payment_status,
            "terms_accepted": profile.terms_accepted,
            "privacy_accepted": profile.privacy_accepted,
            "created_at": profile.created_at,
            "updated_at": profile.updated_at,
        }

        if profile.employer_type == 'COMPANY':
            company = db.query(EmployerCompanyProfile).filter(
                EmployerCompanyProfile.employer_id == profile.id
            ).first()
            if company:
                result.update({
                    "company_name": company.company_name,
                    "contact_person_name": company.contact_person_name,
                    "contact_person_position": company.contact_person_position,
                    "phone": company.phone,
                    "email": company.email,
                    "address": company.address,
                    "website": company.website,
                    "country_id": company.country_id,
                    "region_name": company.region_name,
                    "business_license_document_id": company.business_license_document_id,
                })
                if company.country_id:
                    country = db.query(Country).filter(Country.id == company.country_id).first()
                    if country:
                        result["country_name"] = country.name
        else:
            individual = db.query(EmployerIndividualProfile).filter(
                EmployerIndividualProfile.employer_id == profile.id
            ).first()
            if individual:
                result.update({
                    "full_name": individual.full_name,
                    "phone": individual.phone,
                    "email": individual.email,
                    "address": individual.address,
                    "website": individual.website,
                    "country_id": individual.country_id,
                    "region_name": individual.region_name,
                    "business_license_document_id": individual.business_license_document_id,
                })
                if individual.country_id:
                    country = db.query(Country).filter(Country.id == individual.country_id).first()
                    if country:
                        result["country_name"] = country.name

        return result

    @staticmethod
    def submit_registration(
        db: Session,
        user_id: str,
        terms_accepted: bool,
        privacy_accepted: bool
    ) -> Dict[str, str]:
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.user_id == user_id
        ).first()

        if not profile:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Employer profile not found")

        if profile.submitted_at is not None:
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "Registration already submitted")

        # Update terms
        profile.terms_accepted = terms_accepted
        profile.privacy_accepted = privacy_accepted

        # Required data must be complete before submitting
        if not EmployerService._check_required_complete(db, profile.id):
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST,
                detail="Cannot submit: please complete all required fields before submitting."
            )

        # Mark as submitted
        profile.submitted_at = func.now()
        db.commit()

        # Recalculate completion now that submitted_at is set (→ 50%)
        EmployerService._recalculate_completion(db, profile.id)

        return {"message": "Registration submitted successfully", "status": "APPROVED"}