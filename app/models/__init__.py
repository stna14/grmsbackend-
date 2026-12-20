from app.models.user import User
from app.models.reset_token import PasswordResetToken
from app.models.email_verification import EmailVerification
from app.models.pending_profile_change import PendingProfileChange, ChangeType
from app.models.pending_registration import PendingRegistration
from app.models.configuration import (
    Country,
    Region,
    EducationLevel,
    ExperienceLevel,
    ContractType,
    Language,
    VehicleType,
    DocumentType
)
from app.models.employee import (
    EmployeeProfile,
    EmployeePersonalInformation,
    EmployeeIdentification,
    GuardPermit,
    GuardFirearm,
    GuardUserFirearm,
    GuardSkill,
    GuardUserSkill,
    EmployeeDocument,
    EmployeeRegistrationStatus
)
from app.models.employer import (
    EmployerProfile,
    EmployerCompanyProfile,
    EmployerIndividualProfile,
)
from app.models.job import Job, JobStatus
from app.models.job_application import JobApplication, ApplicationStatus
from app.models.saved_job import SavedJob
from app.models.notification import Notification   
from app.models.verification_item import VerificationItem     # 👈 ADDED
from app.models.device_token import DeviceToken              # 👈 ADDED (FCM)
from app.models.subscription import Subscription, SubscriptionStatus, SubscriptionTier
from app.models.support import GuardSupportKnowledgeBase, GuardSupportChatLog

__all__ = [
    'User',
    'PasswordResetToken',
    'EmailVerification',
    'PendingRegistration',
    'Country',
    'Region',
    'EducationLevel',
    'ExperienceLevel',
    'ContractType',
    'Language',
    'VehicleType',
    'DocumentType',
    'EmployeeProfile',
    'EmployeePersonalInformation',
    'EmployeeIdentification',
    'GuardPermit',
    'GuardFirearm',
    'GuardUserFirearm',
    'GuardSkill',
    'GuardUserSkill',
    'EmployeeDocument',
    'EmployeeRegistrationStatus',
    'EmployerProfile',                  # 👈 ADDED
    'EmployerCompanyProfile',           # 👈 ADDED
    'EmployerIndividualProfile',        # 👈 ADDED
    'Job',
    'JobStatus',
    'JobApplication',
    'ApplicationStatus',
    'SavedJob',
    'PendingProfileChange',
    'ChangeType',
    'Notification',
    'VerificationItem',
    'DeviceToken',                      # 👈 ADDED (FCM)
    'Subscription',
    'SubscriptionStatus',
    'SubscriptionTier',
    'GuardSupportKnowledgeBase',
    'GuardSupportChatLog',
]