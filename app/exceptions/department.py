class DepartmentAlreadyExistsException(Exception):
    def __init__(self):
        super().__init__("Department with this name already exists.")


class DepartmentNotFoundException(Exception):
    def __init__(self):
        super().__init__("Department not found.")