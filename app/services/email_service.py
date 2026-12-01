"""
Email Service using Brevo
"""
from brevo import Brevo
from app.core.config import settings

# Initialize the Brevo client with your API key
client = Brevo(api_key=settings.BREVO_API_KEY)


class EmailService:
    """Service for sending emails using Brevo"""

    @staticmethod
    def _send_email(to_email: str, subject: str, html_content: str, plain_text: str):
        """Helper method to send via Brevo to keep code DRY"""
        try:
            result = client.transactional_emails.send_transac_email(
                sender={"name": "JRMS", "email": settings.EMAIL_FROM},
                to=[{"email": to_email}],
                subject=subject,
                html_content=html_content,
                text_content=plain_text,
            )
            return {"success": True, "data": result}
        except Exception as e:
            print(f"⚠️ Brevo send error: {str(e)}")
            return {"success": False, "error": str(e)}

    @staticmethod
    def send_verification_code(to_email: str, code: str, name: str = "User"):
        """Send email verification code"""
        subject = "Verify Your Email - JRMS"
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px; }}
                .container {{ max-width: 500px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                .logo {{ text-align: center; margin-bottom: 20px; }}
                .logo h1 {{ color: #0F172A; margin: 0; }}
                .code {{ font-size: 32px; font-weight: bold; text-align: center; padding: 20px; background: #f0f4ff; border-radius: 8px; margin: 20px 0; letter-spacing: 5px; color: #2563eb; }}
                .footer {{ text-align: center; color: #666; font-size: 12px; margin-top: 20px; border-top: 1px solid #eee; padding-top: 20px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="logo">
                    <h1>JRMS</h1>
                    <p style="color: #666;">Job Recruitment Management System</p>
                </div>
                <p>Hello <strong>{name}</strong>,</p>
                <p>Thank you for registering! Please use the verification code below to confirm your email address:</p>
                <div class="code">{code}</div>
                <p>This code will expire in <strong>30 minutes</strong>.</p>
                <p>If you didn't create an account, you can safely ignore this email.</p>
                <div class="footer">
                    <p>JRMS - Job Recruitment Management System</p>
                    <p>This is an automated message, please do not reply.</p>
                </div>
            </div>
        </body>
        </html>
        """

        plain_text_content = f"""
        JRMS - Email Verification

        Hello {name},

        Thank you for registering! Please use the verification code below to confirm your email address:

        {code}

        This code will expire in 30 minutes.

        If you didn't create an account, you can safely ignore this email.

        ---
        JRMS - Job Recruitment Management System
        """

        return EmailService._send_email(to_email, subject, html_content, plain_text_content)

    @staticmethod
    def send_password_reset(to_email: str, token: str, name: str = "User"):
        """Send password reset link"""
        reset_link = f"{settings.FRONTEND_URL}/api/v1/auth/reset-password?token={token}"

        subject = "Reset Your Password - JRMS"
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px; }}
                .container {{ max-width: 500px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                .logo {{ text-align: center; margin-bottom: 20px; }}
                .logo h1 {{ color: #0F172A; margin: 0; }}
                .button {{ display: inline-block; background: #2563eb; color: white; padding: 12px 30px; text-decoration: none; border-radius: 6px; margin: 20px 0; font-weight: bold; }}
                .footer {{ text-align: center; color: #666; font-size: 12px; margin-top: 20px; border-top: 1px solid #eee; padding-top: 20px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="logo">
                    <h1>JRMS</h1>
                    <p style="color: #666;">Job Recruitment Management System</p>
                </div>
                <p>Hello <strong>{name}</strong>,</p>
                <p>We received a request to reset your password. Click the button below to create a new password:</p>
                <div style="text-align: center;">
                    <a href="{reset_link}" class="button">Reset Password</a>
                </div>
                <p>This link will expire in <strong>1 hour</strong>.</p>
                <p>If you didn't request a password reset, you can safely ignore this email.</p>
                <div class="footer">
                    <p>JRMS - Job Recruitment Management System</p>
                    <p>This is an automated message, please do not reply.</p>
                </div>
            </div>
        </body>
        </html>
        """

        plain_text_content = f"""
        JRMS - Password Reset

        Hello {name},

        We received a request to reset your password. Click the link below to create a new password:

        {reset_link}

        This link will expire in 1 hour.

        If you didn't request a password reset, you can safely ignore this email.

        ---
        JRMS - Job Recruitment Management System
        """

        return EmailService._send_email(to_email, subject, html_content, plain_text_content)

    @staticmethod
    def send_welcome_email(to_email: str, name: str = "User"):
        """Send welcome email after successful verification"""
        subject = "Welcome to JRMS!"
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px; }}
                .container {{ max-width: 500px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                .logo {{ text-align: center; margin-bottom: 20px; }}
                .logo h1 {{ color: #0F172A; margin: 0; }}
                .welcome {{ font-size: 24px; text-align: center; color: #16A34A; margin: 20px 0; }}
                .footer {{ text-align: center; color: #666; font-size: 12px; margin-top: 20px; border-top: 1px solid #eee; padding-top: 20px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="logo">
                    <h1>JRMS</h1>
                    <p style="color: #666;">Job Recruitment Management System</p>
                </div>
                <div class="welcome">🎉 Welcome to JRMS, {name}!</div>
                <p>Your email has been successfully verified.</p>
                <p>You can now:</p>
                <ul>
                    <li>📱 Complete your profile</li>
                    <li>🔍 Browse available jobs</li>
                    <li>📝 Apply for security guard positions</li>
                    <li>📊 Track your applications</li>
                </ul>
                <p>We're excited to have you on board!</p>
                <p>If you have any questions, feel free to contact our support team.</p>
                <div class="footer">
                    <p>JRMS - Job Recruitment Management System</p>
                    <p>This is an automated message, please do not reply.</p>
                </div>
            </div>
        </body>
        </html>
        """

        plain_text_content = f"""
        Welcome to JRMS, {name}! 🎉

        Your email has been successfully verified.

        You can now:
        - Complete your profile
        - Browse available jobs
        - Apply for security guard positions
        - Track your applications

        We're excited to have you on board!

        If you have any questions, feel free to contact our support team.

        ---
        JRMS - Job Recruitment Management System
        """

        return EmailService._send_email(to_email, subject, html_content, plain_text_content)