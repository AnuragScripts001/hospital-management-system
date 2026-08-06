class PatientNotFoundException(Exception):
    def __init__(self):
        super().__init__("Patient not found.")


class PatientAlreadyExistsException(Exception):
    def __init__(self):
        super().__init__("Patient profile already exists for this user.")


class InvalidPatientUserException(Exception):
    def __init__(self):
        super().__init__("User is not a patient.")