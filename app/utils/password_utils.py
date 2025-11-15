import bcrypt
from typing import Optional


class PasswordUtils:
    """
    Utility class for password hashing and verification using bcrypt
    """
    
    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hash a password using bcrypt.
        
        Args:
            password: The plain text password to hash
            
        Returns:
            String containing the hashed password
        """
        password_bytes = password.encode('utf-8')
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed.decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """
        Verify if a password matches its hash.
        
        Args:
            password: The plain text password to check
            hashed_password: The hashed password to compare against
            
        Returns:
            True if the password matches, False otherwise
        """
        password_bytes = password.encode('utf-8')
        hashed_bytes = hashed_password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, hashed_bytes)

    @staticmethod
    def is_strong_password(password: str) -> tuple[bool, Optional[str]]:
        """
        Check if a password meets strength requirements.
        
        Password must:
        - Be at least 8 characters long
        - Contain at least one lowercase letter
        - Contain at least one uppercase letter
        - Contain at least one digit
        - Contain at least one special character
        
        Args:
            password: The password to check
            
        Returns:
            Tuple containing (is_valid, error_message)
            - is_valid: True if password meets requirements, False otherwise
            - error_message: None if valid, otherwise contains error reason
        """
        import re
        
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
            
        if not re.search(r'[a-z]', password):
            return False, "Password must include at least one lowercase letter"
            
        if not re.search(r'[A-Z]', password):
            return False, "Password must include at least one uppercase letter"
            
        if not re.search(r'[0-9]', password):
            return False, "Password must include at least one number"
            
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            return False, "Password must include at least one special character"
            
        return True, None
