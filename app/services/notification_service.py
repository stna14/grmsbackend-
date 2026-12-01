# app/services/notification_service.py
from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any
from datetime import datetime

from app.models.notification import Notification
from app.models.user import User, UserRole


class NotificationService:
    """
    Central service for creating and managing in-app notifications.

    Respects each user's notification preferences:
      - notifications_enabled       (master switch — blocks everything)
      - notify_new_jobs             (blocks "new_job")
      - notify_application_updates  (blocks "new_application" and "application_status")
    """

    # Maps a notification type to the User column that controls it.
    # Master switch always applies on top of this.
    TYPE_TO_PREFERENCE = {
        "new_job": "notify_new_jobs",
        "new_application": "notify_application_updates",
        "application_status": "notify_application_updates",
        # "new_signup" and "system" → master toggle only
    }

    # ============================================================
    # PUSH (FCM)
    # ============================================================

    @staticmethod
    def send_push(
        db: Session,
        user_id: str,
        title: str,
        body: str,
        data: Optional[Dict[str, Any]] = None,
    ) -> int:
        """
        Send an FCM push to every device token registered for this user.
        Returns the number of successful sends. Never raises.
        """
        # Defensive imports — allow this file to load before Step 5's
        # DeviceToken model and before firebase-admin is installed.
        try:
            from app.models.device_token import DeviceToken
        except ImportError:
            print("⚠️ DeviceToken model not available — skipping push")
            return 0

        try:
            from app.core.firebase import send_fcm
        except ImportError:
            print("⚠️ firebase core not available — skipping push")
            return 0

        try:
            tokens = (
                db.query(DeviceToken)
                .filter(DeviceToken.user_id == user_id)
                .all()
            )
        except Exception as e:
            print(f"⚠️ Failed to query device tokens: {e}")
            return 0

        if not tokens:
            return 0

        payload = data or {"screen": "notifications"}

        sent = 0
        stale_ids: List[str] = []

        for t in tokens:
            ok = send_fcm(t.token, title, body, payload)
            if ok:
                sent += 1
            else:
                # Token is dead (uninstalled / expired). Mark for cleanup.
                stale_ids.append(t.id)

        # Clean up stale tokens so we don't keep retrying them
        if stale_ids:
            try:
                db.query(DeviceToken).filter(
                    DeviceToken.id.in_(stale_ids)
                ).delete(synchronize_session=False)
                db.commit()
            except Exception as e:
                print(f"⚠️ Failed to clean stale device tokens: {e}")

        return sent

    # ============================================================
    # PREFERENCE CHECK
    # ============================================================

    @staticmethod
    def _allowed_for_user(db: Session, user_id: str, type: str) -> bool:
        """Return True if the user's preferences allow this notification type."""
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return False

        # Master switch
        if not user.notifications_enabled:
            return False

        # Specific category
        pref_attr = NotificationService.TYPE_TO_PREFERENCE.get(type)
        if pref_attr and not getattr(user, pref_attr, True):
            return False

        return True

    # ============================================================
    # CREATE
    # ============================================================

    @staticmethod
    def create(
        db: Session,
        user_id: str,
        type: str,
        title: str,
        body: Optional[str] = None,
        related_entity_type: Optional[str] = None,
        related_entity_id: Optional[str] = None,
    ) -> Optional[Notification]:
        # 🔕 Respect user preferences
        if not NotificationService._allowed_for_user(db, user_id, type):
            return None

        try:
            notif = Notification(
                user_id=user_id,
                type=type,
                title=title,
                body=body,
                related_entity_type=related_entity_type,
                related_entity_id=related_entity_id,
            )
            db.add(notif)
            db.commit()
            db.refresh(notif)
        except Exception as e:
            print(f"⚠️ Failed to create notification: {e}")
            try:
                db.rollback()
            except Exception:
                pass
            return None

        # 🔔 Fire FCM push (never breaks notification creation)
        try:
            NotificationService.send_push(
                db,
                user_id,
                title,
                body or "",
                data={"screen": "notifications", "type": type},
            )
        except Exception as e:
            print(f"⚠️ Push failed in create() for {user_id}: {e}")

        return notif

    # ============================================================
    # CREATE MANY (bulk)
    # ============================================================

    @staticmethod
    def create_many(
        db: Session,
        user_ids: List[str],
        type: str,
        title: str,
        body: Optional[str] = None,
        related_entity_type: Optional[str] = None,
        related_entity_id: Optional[str] = None,
    ) -> int:
        # 🔕 Filter out users whose preferences block this type
        allowed_ids = [
            uid for uid in user_ids
            if NotificationService._allowed_for_user(db, uid, type)
        ]
        if not allowed_ids:
            return 0

        count = 0
        try:
            notifs = [
                Notification(
                    user_id=uid,
                    type=type,
                    title=title,
                    body=body,
                    related_entity_type=related_entity_type,
                    related_entity_id=related_entity_id,
                )
                for uid in allowed_ids
            ]
            db.add_all(notifs)
            db.commit()
            count = len(notifs)
        except Exception as e:
            print(f"⚠️ Failed to create bulk notifications: {e}")
            try:
                db.rollback()
            except Exception:
                pass
            return 0

        # 🔔 Fire FCM pushes for every recipient
        for uid in allowed_ids:
            try:
                NotificationService.send_push(
                    db,
                    uid,
                    title,
                    body or "",
                    data={"screen": "notifications", "type": type},
                )
            except Exception as e:
                print(f"⚠️ Push failed in create_many() for {uid}: {e}")

        return count

    # ============================================================
    # HELPERS — target audience queries
    # ============================================================

    @staticmethod
    def get_all_admin_ids(db: Session) -> List[str]:
        rows = (
            db.query(User.id)
            .filter(User.role == UserRole.ADMIN)
            .all()
        )
        return [r[0] for r in rows]

    # ============================================================
    # NOTIFY ADMIN
    # ============================================================

    @staticmethod
    def notify_admins_new_job(
        db: Session,
        job_title: str,
        company_name: str,
        job_id: str,
    ) -> int:
        admin_ids = NotificationService.get_all_admin_ids(db)
        if not admin_ids:
            return 0
        return NotificationService.create_many(
            db,
            user_ids=admin_ids,
            type="new_job",
            title="New job submitted for review",
            body=f"'{job_title}' by {company_name} is waiting for approval.",
            related_entity_type="job",
            related_entity_id=job_id,
        )

    @staticmethod
    def notify_admins_new_signup(
        db: Session,
        role: str,
        display_name: str,
        user_id: str,
    ) -> int:
        admin_ids = NotificationService.get_all_admin_ids(db)
        if not admin_ids:
            return 0
        role_label = "Employer" if role.upper() == "EMPLOYER" else (
            "Employee" if role.upper() == "EMPLOYEE" else role
        )
        return NotificationService.create_many(
            db,
            user_ids=admin_ids,
            type="new_signup",
            title=f"New {role_label} signed up",
            body=f"{display_name} just registered on the platform.",
            related_entity_type="user",
            related_entity_id=user_id,
        )

    # ============================================================
    # NOTIFY EMPLOYER — new application
    # ============================================================

    @staticmethod
    def notify_employer_new_application(
        db: Session,
        employer_user_id: str,
        employee_name: str,
        job_title: str,
        application_id: str,
        job_id: str,
    ) -> Optional[Notification]:
        return NotificationService.create(
            db,
            user_id=employer_user_id,
            type="new_application",
            title="New application received",
            body=f"{employee_name} applied for '{job_title}'.",
            related_entity_type="application",
            related_entity_id=application_id,
        )

    # ============================================================
    # NOTIFY EMPLOYEE — application status changed
    # ============================================================

    @staticmethod
    def notify_employee_application_status(
        db: Session,
        employee_user_id: str,
        new_status: str,
        job_title: str,
        company_name: str,
        application_id: str,
        job_id: str,
    ) -> Optional[Notification]:
        status_label = new_status.replace("_", " ").capitalize()
        return NotificationService.create(
            db,
            user_id=employee_user_id,
            type="application_status",
            title=f"Application {status_label}",
            body=f"Your application for '{job_title}' at {company_name} is now {status_label}.",
            related_entity_type="application",
            related_entity_id=application_id,
        )

    # ============================================================
    # READ / LIST / COUNT
    # ============================================================

    @staticmethod
    def list_for_user(
        db: Session,
        user_id: str,
        only_unread: bool = False,
        limit: int = 50,
        offset: int = 0,
    ) -> Dict[str, Any]:
        base = db.query(Notification).filter(Notification.user_id == user_id)
        unread_count = (
            base.filter(Notification.is_read.is_(False)).count()
        )

        q = base
        if only_unread:
            q = q.filter(Notification.is_read.is_(False))

        total = q.count()

        rows = (
            q.order_by(Notification.created_at.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

        return {
            "items": rows,
            "unread_count": unread_count,
            "total": total,
        }

    @staticmethod
    def unread_count(db: Session, user_id: str) -> int:
        return (
            db.query(Notification)
            .filter(
                Notification.user_id == user_id,
                Notification.is_read.is_(False),
            )
            .count()
        )

    # ============================================================
    # MARK AS READ
    # ============================================================

    @staticmethod
    def mark_read(db: Session, user_id: str, notification_id: str) -> bool:
        notif = (
            db.query(Notification)
            .filter(
                Notification.id == notification_id,
                Notification.user_id == user_id,
            )
            .first()
        )
        if not notif:
            return False
        if not notif.is_read:
            notif.is_read = True
            notif.read_at = datetime.utcnow()
            db.commit()
        return True

    @staticmethod
    def mark_all_read(db: Session, user_id: str) -> int:
        rows = (
            db.query(Notification)
            .filter(
                Notification.user_id == user_id,
                Notification.is_read.is_(False),
            )
            .all()
        )
        now = datetime.utcnow()
        for n in rows:
            n.is_read = True
            n.read_at = now
        db.commit()
        return len(rows)

    # ============================================================
    # DELETE
    # ============================================================

    @staticmethod
    def delete(db: Session, user_id: str, notification_id: str) -> bool:
        notif = (
            db.query(Notification)
            .filter(
                Notification.id == notification_id,
                Notification.user_id == user_id,
            )
            .first()
        )
        if not notif:
            return False
        db.delete(notif)
        db.commit()
        return True