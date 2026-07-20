class EmailAlreadyExistsException(Exception):
    """Raised when attempting to register with existing email"""
    
    def __init__(self):
        super().__init__("Email already registered")
    
    