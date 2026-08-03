class DoctorNotFoundException(Exception):
    def __init__(self):
        super().__init__("Doctor not found.")


class DoctorAlreadyExistsException(Exception):
    def __init__(self):
        super().__init__("Doctor profile already exists for this user.")


class DoctorLicenseAlreadyExistsException(Exception):
    def __init__(self):
        super().__init__("License number already exists.")


class InvalidDoctorUserException(Exception):
    def __init__(self):
        super().__init__("User is not a doctor.")


class DepartmentNotFoundForDoctorException(Exception):
    def __init__(self):
        super().__init__("Department not found.")