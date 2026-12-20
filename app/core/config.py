from typing import List, Optional
import json
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Database Credentials
    DATABASE_URL: str

    # JWT Authentication
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    # System Default Admin
    ADMIN_EMAIL: str
    ADMIN_PASSWORD: str

    # File Upload Directory
    UPLOAD_DIR: str = "./uploads"

    # Public URL of this backend (used in email links — password reset, etc.)
    FRONTEND_URL: str = "https://drmsbackend.onrender.com"

    # Raw CORS origins string passed via Render or .env
    ALLOWED_ORIGINS: Optional[str] = None

    
    # Email Service Configuration (Brevo)
    BREVO_API_KEY: str
    EMAIL_FROM: str
    
    # SMS Service Configuration (SMSala)
    SMS_API_TOKEN: str
    SMS_SENDER_ID: str

    # Google Gemini
    GEMINI_API_KEY: str
    GEMINI_MODEL: str = "gemini-3.5-flash-lite"

    # Cloudflare R2 (file storage)
    R2_ACCESS_KEY_ID: str = ""
    R2_SECRET_ACCESS_KEY: str = ""
    R2_ENDPOINT_URL: str = ""
    R2_BUCKET_NAME: str = "drms-uploads"
    R2_PUBLIC_URL: str = ""

    # Modern Pydantic V2 Settings Config
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"  # Ignores unexpected env variables on Render
    )

    @property
    def allowed_origins_list(self) -> List[str]:
        """
        Parses ALLOWED_ORIGINS into a clean Python list.
        Accepts BOTH formats:
          - JSON array:   ["http://a.com","http://b.com"]
          - Comma list:   http://a.com,http://b.com
          - Wildcard:     *
        """
        if self.ALLOWED_ORIGINS:
            raw = self.ALLOWED_ORIGINS.strip()

            # Wildcard
            if raw == "*":
                return ["*"]

            # Try JSON array first
            if raw.startswith("["):
                try:
                    parsed = json.loads(raw)
                    if isinstance(parsed, list):
                        return [str(o).strip() for o in parsed if str(o).strip()]
                except json.JSONDecodeError:
                    pass  # fall through to comma split

            # Fallback: comma-separated
            origins = [o.strip() for o in raw.split(",") if o.strip()]
            if origins:
                return origins

        # Fallback origins if ALLOWED_ORIGINS is not defined
        return [
            "https://drmsbackend.onrender.com",
            "http://localhost:3000",
            "http://localhost:5173",
            "http://127.0.0.1:8000",
            "http://localhost:8000",
        ]


# Instantiated settings object to import across the app
settings = Settings()