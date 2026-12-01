import requests
from app.core.config import settings

class SMSService:
    """Service for sending SMS via Swala SMS"""

    @staticmethod
    def send_otp_sms(phone_number: str, code: str):
        """Send the OTP code via SMS"""
        try:
            url = "https://swalasms.com/api/v1/sms/messages"

            # Standard JSON payload for Swala
            payload = {
                "recipient": phone_number,       # e.g., "+255712345678"
                "sender_id": settings.SMS_SENDER_ID, # e.g., "DRMS"
                "message": f"Your JRMS verification code is: {code}. Do not share this code."
            }

            headers = {
                "Authorization": f"Bearer {settings.SMS_API_TOKEN}",
                "Content-Type": "application/json"
            }

            response = requests.post(url, json=payload, headers=headers, timeout=10)

            if response.status_code in [200, 201, 202]:
                print(f"✅ SMS OTP sent to {phone_number}")
                return {"success": True, "data": response.json()}
            else:
                print(f"⚠️ Swala SMS error: {response.text}")
                return {"success": False, "error": response.text}

        except Exception as e:
            print(f"⚠️ SMS send error: {str(e)}")
            return {"success": False, "error": str(e)}