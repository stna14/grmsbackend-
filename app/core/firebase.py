"""
Firebase Admin SDK initialization.

The service account JSON is read from the FIREBASE_SERVICE_ACCOUNT
environment variable. On Render, this env var holds the full JSON
contents of the Firebase service account key.

Locally, you can set the same env var, or fall back to a file path via
FIREBASE_SERVICE_ACCOUNT_FILE if you prefer.
"""

import json
import os
from typing import Optional

import firebase_admin
from firebase_admin import credentials, messaging


_firebase_app: Optional[firebase_admin.App] = None
_initialized = False


def init_firebase() -> bool:
    """
    Initialize the Firebase Admin SDK once.
    Returns True on success, False if not configured.
    """
    global _firebase_app, _initialized

    if _initialized:
        return True

    # 1) Prefer inline JSON from env var (production — Render)
    sa_json = os.getenv("FIREBASE_SERVICE_ACCOUNT")

    # 2) Fall back to a file path (local dev convenience)
    if not sa_json:
        sa_path = os.getenv("FIREBASE_SERVICE_ACCOUNT_FILE")
        if sa_path and os.path.exists(sa_path):
            with open(sa_path, "r", encoding="utf-8") as f:
                sa_json = f.read()

    if not sa_json:
        print("⚠️ Firebase not initialized: FIREBASE_SERVICE_ACCOUNT env var is missing")
        return False

    try:
        cred_dict = json.loads(sa_json)
        cred = credentials.Certificate(cred_dict)
        _firebase_app = firebase_admin.initialize_app(cred)
        _initialized = True
        print("✅ Firebase Admin SDK initialized")
        return True
    except Exception as e:
        print(f"⚠️ Firebase init failed: {e}")
        return False


def send_fcm(
    token: str,
    title: str,
    body: str,
    data: Optional[dict] = None,
) -> bool:
    """
    Send a single push notification via FCM.
    Returns True on success, False on failure.
    Never raises — logs and returns False on error.
    """
    if not _initialized:
        print("⚠️ send_fcm called but Firebase is not initialized")
        return False

    try:
        # FCM data values must all be strings
        string_data = {k: str(v) for k, v in (data or {}).items()}

        message = messaging.Message(
            token=token,
            notification=messaging.Notification(title=title, body=body),
            data=string_data,
            android=messaging.AndroidConfig(
                priority="high",
                notification=messaging.AndroidNotification(
                    channel_id="drms_default",
                    sound="default",
                ),
            ),
        )
        response = messaging.send(message)
        print(f"✅ FCM sent: {response}")
        return True
    except messaging.UnregisteredError:
        # Token is stale — caller should delete it
        print("⚠️ FCM token unregistered (stale)")
        return False
    except Exception as e:
        print(f"⚠️ FCM send failed: {e}")
        return False