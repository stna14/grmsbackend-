# app/services/verification_service.py
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import Optional, List, Dict, Any
from datetime import datetime

from app.models.verification_item import VerificationItem
from app.models.user import User, UserRole


class VerificationService:
    """
    Handles per-document verification for EMPLOYEE and EMPLOYER users.

    Required documents (must be 'approved' for the user to be FULLY VERIFIED):
      EMPLOYER: business_license (company)

    Optional documents (tracked, but don't block full verification):
      EMPLOYEE: nida_number, id_front_image, permit_number, permit_image,
                permit_expiry_date, firearms, cv, academic_certificate,
                trade_certificate
      EMPLOYER: nida_number
    """

    # ============================================================
    # DOCUMENT TYPE CONSTANTS
    # ============================================================

    EMP_DOC_NIDA_NUMBER = "nida_number"
    EMP_DOC_ID_FRONT_IMAGE = "id_front_image"
    EMP_DOC_PERMIT_NUMBER = "permit_number"
    EMP_DOC_PERMIT_IMAGE = "permit_image"
    EMP_DOC_PERMIT_EXPIRY_DATE = "permit_expiry_date"
    EMP_DOC_FIREARMS = "firearms"
    EMP_DOC_CV = "cv"
    EMP_DOC_ACADEMIC = "academic_certificate"
    EMP_DOC_TRADE = "trade_certificate"

    EMPLOYER_DOC_BUSINESS_LICENSE = "business_license"
    EMPLOYER_DOC_NIDA_NUMBER = "nida_number"

    REQUIRED_BY_ROLE = {
        "EMPLOYEE": {EMP_DOC_PERMIT_NUMBER, EMP_DOC_PERMIT_IMAGE},
        "EMPLOYER": {EMPLOYER_DOC_BUSINESS_LICENSE},
    }

    ALL_EMPLOYEE_TYPES = [
        EMP_DOC_NIDA_NUMBER,
        EMP_DOC_ID_FRONT_IMAGE,
        EMP_DOC_PERMIT_NUMBER,
        EMP_DOC_PERMIT_IMAGE,
        EMP_DOC_PERMIT_EXPIRY_DATE,
        EMP_DOC_FIREARMS,
        EMP_DOC_CV,
        EMP_DOC_ACADEMIC,
        EMP_DOC_TRADE,
    ]

    ALL_EMPLOYER_TYPES = [
        EMPLOYER_DOC_BUSINESS_LICENSE,
        EMPLOYER_DOC_NIDA_NUMBER,
    ]

    # ============================================================
    # UPSERT — called when user uploads/saves a document
    # ============================================================

    @staticmethod
    def upsert(
        db: Session,
        user_id: str,
        role: str,
        document_type: str,
    ) -> VerificationItem:
        """
        Create or reset a verification item to 'pending'.
        Re-upload of a rejected document resets it back to pending.
        Also triggers auto-demote check (if user was APPROVED).
        """
        item = (
            db.query(VerificationItem)
            .filter(
                VerificationItem.user_id == user_id,
                VerificationItem.document_type == document_type,
            )
            .first()
        )

        if item:
            item.status = "pending"
            item.rejection_reason = None
            item.reviewed_at = None
        else:
            item = VerificationItem(
                user_id=user_id,
                role=role.upper(),
                document_type=document_type,
                status="pending",
            )
            db.add(item)

        db.commit()
        db.refresh(item)

        # 🔽 NEW: auto-demote if a required doc was reset to pending
        try:
            VerificationService._maybe_demote(db, user_id, role.upper())
        except Exception as e:
            print(f"⚠️ auto-demote (upsert) failed: {e}")

        return item

    @staticmethod
    def upsert_many(
        db: Session,
        user_id: str,
        role: str,
        document_types: List[str],
    ) -> List[VerificationItem]:
        result = []
        for doc_type in document_types:
            try:
                result.append(
                    VerificationService.upsert(db, user_id, role, doc_type)
                )
            except Exception as e:
                print(f"⚠️ upsert_many failed for {doc_type}: {e}")
        return result

    # ============================================================
    # AUTO-SYNC — safe fallback for docs uploaded before the hook
    # ============================================================

    @staticmethod
    def _sync_from_source(db: Session, user_id: str, role: str) -> None:
        """
        Look at source tables. For each document_type that has data but no
        verification row, create one with status='pending'.
        Existing rows are left untouched.
        """
        from app.models.employee import (
            EmployeeProfile,
            EmployeeIdentification,
            EmployeeDocument,
        )
        from app.models.employer import (
            EmployerProfile,
            EmployerCompanyProfile,
            EmployerIndividualProfile,
        )

        role_upper = role.upper()

        if role_upper == "EMPLOYEE":
            emp = db.query(EmployeeProfile).filter(
                EmployeeProfile.user_id == user_id
            ).first()
            if not emp:
                return

            ident = db.query(EmployeeIdentification).filter(
                EmployeeIdentification.employee_id == emp.id
            ).first()
            docs = db.query(EmployeeDocument).filter(
                EmployeeDocument.employee_id == emp.id
            ).all()

            has = {
                "nida_number": bool(
                    ident and ident.id_number and ident.id_number.strip()
                ),
                "cv": any(d.document_type_code == "cv" for d in docs),
                "academic_certificate": any(
                    d.document_type_code == "academic_certificate" for d in docs
                ),
                "trade_certificate": any(
                    d.document_type_code == "trade_certificate" for d in docs
                ),
            }
        else:
            emp = db.query(EmployerProfile).filter(
                EmployerProfile.user_id == user_id
            ).first()
            if not emp:
                return

            has = {"business_license": False, "nida_number": False}
            if emp.employer_type == "COMPANY":
                comp = db.query(EmployerCompanyProfile).filter(
                    EmployerCompanyProfile.employer_id == emp.id
                ).first()
                if comp:
                    has["business_license"] = bool(
                        comp.business_license_document_id
                        and comp.business_license_document_id.strip()
                    )
            else:
                indiv = db.query(EmployerIndividualProfile).filter(
                    EmployerIndividualProfile.employer_id == emp.id
                ).first()
                if indiv:
                    has["nida_number"] = bool(
                        indiv.nida_number and indiv.nida_number.strip()
                    )

        existing = {
            v.document_type
            for v in db.query(VerificationItem).filter(
                VerificationItem.user_id == user_id
            ).all()
        }

        created = False
        for doc_type, present in has.items():
            if present and doc_type not in existing:
                db.add(VerificationItem(
                    user_id=user_id,
                    role=role_upper,
                    document_type=doc_type,
                    status="pending",
                ))
                created = True

        if created:
            db.commit()

    # ============================================================
    # READ — for a user
    # ============================================================

    @staticmethod
    def get_for_user(db: Session, user_id: str) -> List[VerificationItem]:
        return (
            db.query(VerificationItem)
            .filter(VerificationItem.user_id == user_id)
            .order_by(desc(VerificationItem.updated_at))
            .all()
        )

    @staticmethod
    def get_one(
        db: Session, user_id: str, document_type: str
    ) -> Optional[VerificationItem]:
        return (
            db.query(VerificationItem)
            .filter(
                VerificationItem.user_id == user_id,
                VerificationItem.document_type == document_type,
            )
            .first()
        )

    # ============================================================
    # ADMIN ACTIONS
    # ============================================================

    @staticmethod
    def approve(
        db: Session, item_id: str
    ) -> Optional[VerificationItem]:
        item = db.query(VerificationItem).filter(
            VerificationItem.id == item_id
        ).first()
        if not item:
            return None
        item.status = "approved"
        item.rejection_reason = None
        item.reviewed_at = datetime.utcnow()
        db.commit()
        db.refresh(item)

        # 🔽 NEW: auto-promote if all required docs are now approved
        try:
            VerificationService._maybe_promote(db, item.user_id, item.role)
        except Exception as e:
            print(f"⚠️ auto-promote (approve) failed: {e}")

        return item

    @staticmethod
    def reject(
        db: Session, item_id: str, reason: str
    ) -> Optional[VerificationItem]:
        if not reason or not reason.strip():
            raise ValueError("Rejection reason is required")
        item = db.query(VerificationItem).filter(
            VerificationItem.id == item_id
        ).first()
        if not item:
            return None
        item.status = "rejected"
        item.rejection_reason = reason.strip()
        item.reviewed_at = datetime.utcnow()
        db.commit()
        db.refresh(item)

        # 🔽 NEW: auto-demote if a required doc is now rejected
        try:
            VerificationService._maybe_demote(db, item.user_id, item.role)
        except Exception as e:
            print(f"⚠️ auto-demote (reject) failed: {e}")

        return item

    @staticmethod
    def approve_all_for_user(
        db: Session, user_id: str
    ) -> int:
        items = (
            db.query(VerificationItem)
            .filter(
                VerificationItem.user_id == user_id,
                VerificationItem.status == "pending",
            )
            .all()
        )
        now = datetime.utcnow()
        for item in items:
            item.status = "approved"
            item.rejection_reason = None
            item.reviewed_at = now
        db.commit()

        # 🔽 NEW: auto-promote after bulk approve
        try:
            if items:
                VerificationService._maybe_promote(
                    db, user_id, items[0].role
                )
        except Exception as e:
            print(f"⚠️ auto-promote (approve-all) failed: {e}")

        return len(items)

    @staticmethod
    def reject_all_for_user(
        db: Session, user_id: str, reason: str
    ) -> int:
        if not reason or not reason.strip():
            raise ValueError("Rejection reason is required")
        items = (
            db.query(VerificationItem)
            .filter(
                VerificationItem.user_id == user_id,
                VerificationItem.status == "pending",
            )
            .all()
        )
        now = datetime.utcnow()
        for item in items:
            item.status = "rejected"
            item.rejection_reason = reason.strip()
            item.reviewed_at = now
        db.commit()

        # 🔽 NEW: auto-demote after bulk reject
        try:
            if items:
                VerificationService._maybe_demote(
                    db, user_id, items[0].role
                )
        except Exception as e:
            print(f"⚠️ auto-demote (reject-all) failed: {e}")

        return len(items)

    # ============================================================
    # AUTO-PROMOTE / AUTO-DEMOTE (NEW)
    # ============================================================

    @staticmethod
    def _maybe_promote(db: Session, user_id: str, role: str) -> None:
        """
        If all required documents for this role are approved, flip:
          - EMPLOYEE  → employee_profiles.registration_status = APPROVED
          - EMPLOYER  → employer_profiles.verification_status = VERIFIED
        Also recalculates profile_completion_percent.
        """
        if not VerificationService.is_fully_verified(db, user_id, role):
            return

        role_upper = role.upper()

        if role_upper == "EMPLOYEE":
            from app.models.employee import (
                EmployeeProfile,
                EmployeeRegistrationStatus,
            )
            from app.services.employee_service import EmployeeService

            emp = db.query(EmployeeProfile).filter(
                EmployeeProfile.user_id == user_id
            ).first()
            if not emp:
                return
            if emp.registration_status == EmployeeRegistrationStatus.APPROVED:
                return  # already approved — nothing to do

            emp.registration_status = EmployeeRegistrationStatus.APPROVED
            emp.profile_completion_percent = EmployeeService.calculate_completion(
                emp.id, db
            )
            db.commit()
            db.refresh(emp)

        elif role_upper == "EMPLOYER":
            from app.models.employer import EmployerProfile
            from app.services.employer_service import EmployerService

            emp = db.query(EmployerProfile).filter(
                EmployerProfile.user_id == user_id
            ).first()
            if not emp:
                return
            if (emp.verification_status or "").upper() == "VERIFIED":
                return  # already verified

            emp.verification_status = "VERIFIED"
            db.commit()
            EmployerService._recalculate_completion(db, emp.id)

    @staticmethod
    def _maybe_demote(db: Session, user_id: str, role: str) -> None:
        """
        If the user is NOT fully verified anymore (a required doc was
        rejected or reset to pending), revert:
          - EMPLOYEE  → APPROVED back to SUBMITTED
          - EMPLOYER  → VERIFIED back to PENDING
        Also recalculates profile_completion_percent.
        """
        if VerificationService.is_fully_verified(db, user_id, role):
            return  # still fully verified — nothing to do

        role_upper = role.upper()

        if role_upper == "EMPLOYEE":
            from app.models.employee import (
                EmployeeProfile,
                EmployeeRegistrationStatus,
            )
            from app.services.employee_service import EmployeeService

            emp = db.query(EmployeeProfile).filter(
                EmployeeProfile.user_id == user_id
            ).first()
            if not emp:
                return
            if emp.registration_status != EmployeeRegistrationStatus.APPROVED:
                return  # not currently approved — nothing to demote

            emp.registration_status = EmployeeRegistrationStatus.SUBMITTED
            emp.profile_completion_percent = EmployeeService.calculate_completion(
                emp.id, db
            )
            db.commit()
            db.refresh(emp)

        elif role_upper == "EMPLOYER":
            from app.models.employer import EmployerProfile
            from app.services.employer_service import EmployerService

            emp = db.query(EmployerProfile).filter(
                EmployerProfile.user_id == user_id
            ).first()
            if not emp:
                return
            if (emp.verification_status or "").upper() != "VERIFIED":
                return  # not verified — nothing to demote

            emp.verification_status = "PENDING"
            db.commit()
            EmployerService._recalculate_completion(db, emp.id)

    # ============================================================
    # FULL VERIFICATION LOGIC
    # ============================================================

    @staticmethod
    def is_fully_verified(db: Session, user_id: str, role: str) -> bool:
        """
        Fully verified = every REQUIRED document for this role is approved.
        """
        required = VerificationService.REQUIRED_BY_ROLE.get(role.upper())
        if not required:
            return False

        items = (
            db.query(VerificationItem)
            .filter(VerificationItem.user_id == user_id)
            .all()
        )
        status_by_type = {i.document_type: i.status for i in items}

        for doc_type in required:
            if status_by_type.get(doc_type) != "approved":
                return False
        return True

    @staticmethod
    def get_status_summary(
        db: Session, user_id: str, role: str
    ) -> Dict[str, Any]:
        """
        Returns a dict used by admin and mobile UIs.
        Auto-syncs any missing verification rows from source tables first.
        """
        # 🔄 Auto-sync from source tables (handles docs uploaded before the hook)
        try:
            VerificationService._sync_from_source(db, user_id, role)
        except Exception as e:
            print(f"⚠️ verification sync failed: {e}")

        items = VerificationService.get_for_user(db, user_id)
        role_upper = role.upper()

        all_types = (
            VerificationService.ALL_EMPLOYEE_TYPES
            if role_upper == "EMPLOYEE"
            else VerificationService.ALL_EMPLOYER_TYPES
        )
        required = VerificationService.REQUIRED_BY_ROLE.get(role_upper, set())

        existing = {i.document_type: i for i in items}
        summary = []
        for doc_type in all_types:
            item = existing.get(doc_type)
            summary.append({
                "id": item.id if item else None,
                "document_type": doc_type,
                "required": doc_type in required,
                "status": item.status if item else "not_uploaded",
                "rejection_reason": item.rejection_reason if item else None,
                "reviewed_at": (
                    item.reviewed_at.isoformat()
                    if item and item.reviewed_at
                    else None
                ),
            })

        if VerificationService.is_fully_verified(db, user_id, role_upper):
            overall = "fully_verified"
        elif any(s["status"] == "rejected" for s in summary):
            overall = "action_required"
        else:
            overall = "pending"

        return {
            "overall_status": overall,
            "is_fully_verified": overall == "fully_verified",
            "documents": summary,
        }