import re

class PasswordValidator:
    """Password validation utility"""

    @staticmethod
    def validate(password: str) -> tuple[bool, str]:
        """
        Validate password strength.
        Returns: (is_valid, error_message)
        """
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"

        if not any(c.isupper() for c in password):
            return False, "Password must contain at least one uppercase letter (A-Z)"

        if not any(c.islower() for c in password):
            return False, "Password must contain at least one lowercase letter (a-z)"

        if not any(c.isdigit() for c in password):
            return False, "Password must contain at least one number (0-9)"

        special_chars = "!@#$%^&*()_+-=[]{};:'\",.<>/?|"
        if not any(c in special_chars for c in password):
            return False, "Password must contain at least one special character (!@#$%^&*()_+-=[]{};:'\",.<>/?|)"

        return True, "Password is strong"

    @staticmethod
    def get_strength(password: str) -> tuple[str, str]:
        """
        Get password strength level.
        Returns: (level, color)
        """
        score = 0
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        if any(c.isupper() for c in password):
            score += 1
        if any(c.islower() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        special_chars = "!@#$%^&*()_+-=[]{};:'\",.<>/?|"
        if any(c in special_chars for c in password):
            score += 1

        if score >= 6:
            return "Strong", "green"
        elif score >= 4:
            return "Medium", "orange"
        else:
            return "Weak", "red"
