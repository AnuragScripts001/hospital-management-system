class EmailAlreadyExistsException(Exception):
    """Raised when attempting to register with existing email"""
    
    def __init__(self):
        super().__init__("Email already registered")
    
    
class InvalidCredentialsException(Exception):
    """Raised when user enters wrong email or password"""
    
    def __init__(self):
        super().__init__(" InValid Email or Password")
        
        
class InvalidTokenException(Exception):
    """Raised when the token is expired"""
    
    def __init__(self):
            super().__init__("Token is Expired")
            

class UserInactiveException(Exception):
    """Raised when user is Inactive"""
    
    def __init__(self):
         super().__init__("User Inactive")
        

class PermissionDeniedException(Exception):
    """Raised when user does not have permission."""

    def __init__(self):
        super().__init__("You do not have permission to perform this action.")