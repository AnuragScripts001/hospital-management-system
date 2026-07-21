class EmailAlreadyExistsException(Exception):
    """Raised when attempting to register with existing email"""
    
    def __init__(self):
        super().__init__("Email already registered")
    
    
class InvalidCredentialsExceptions(Exception):
    """Raised when user enters wrong email or password"""
    
    def __init__(self, ):
        super().__init__(" InValid Email or Password")
        
        