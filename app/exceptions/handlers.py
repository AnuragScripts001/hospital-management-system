from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.auth import (
    EmailAlreadyExistsException,
    InvalidCredentialsException,
    InvalidTokenException,
    UserInactiveException,
    PermissionDeniedException
)
from app.exceptions.department import (
    DepartmentAlreadyExistsException,
    DepartmentNotFoundException,
)

from app.exceptions.doctor import(
    DoctorAlreadyExistsException,
    DoctorLicenseAlreadyExistsException,
    DoctorNotFoundException,
    InvalidDoctorUserException,
)

from app.exceptions.patient import (
    PatientNotFoundException,
    PatientAlreadyExistsException,
    InvalidPatientUserException,
)


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(EmailAlreadyExistsException)
    async def email_exists_exception_handler(
        request: Request,
        exc: EmailAlreadyExistsException,
    ):
        return JSONResponse(
            status_code=409,
            content={
                "detail": str(exc),
            },
        )

    @app.exception_handler(InvalidCredentialsException)
    async def invalid_credentials_exception_handler(
        request: Request,
        exc: InvalidCredentialsException,
    ):
        return JSONResponse(
            status_code=401,
            content={
                "detail": str(exc),
            },
        )

    @app.exception_handler(InvalidTokenException)
    async def invalid_token_exception_handler(
        request: Request,
        exc: InvalidTokenException,
    ):
        return JSONResponse(
            status_code=401,
            content={
                "detail": str(exc),
            },
        )
    
    @app.exception_handler(UserInactiveException)
    async def inactive_user_exception_handler(
            request: Request,
            exc: UserInactiveException,
        ):
            return JSONResponse(
                status_code=403,
                content={
                    "detail": str(exc),
                },
            )
            
    @app.exception_handler(PermissionDeniedException)
    async def permission_denied_handler(
        request: Request,
        exc: PermissionDeniedException,
    ):
        return JSONResponse(
            status_code=403,
            content={
                "detail": str(exc),
            },
    )
        
    
    @app.exception_handler(DepartmentAlreadyExistsException)
    async def department_exists_handler(request: Request, exc: DepartmentAlreadyExistsException):
        return JSONResponse(
            status_code=409,
            content={"detail": str(exc)},
        )


    @app.exception_handler(DepartmentNotFoundException)
    async def department_not_found_handler(request: Request, exc: DepartmentNotFoundException):
        return JSONResponse(
            status_code=404,
            content={"detail": str(exc)},
        )
        
        
        
    @app.exception_handler(DoctorAlreadyExistsException)
    async def doctor_already_exists_exception_handler(request: Request, exc: DoctorAlreadyExistsException):
        return JSONResponse(
            status_code=409,
            content={"detail": str(exc)},
        )
        
    @app.exception_handler(DoctorNotFoundException)
    async def doctor_not_found_exception_handler(request: Request, exc: DoctorNotFoundException):
        return JSONResponse(
            status_code=404,
            content={"detail": str(exc)},
        )
        
    @app.exception_handler(DoctorLicenseAlreadyExistsException)
    async def doctor_licence_already_exists_exception_handler(request: Request, exc: DoctorLicenseAlreadyExistsException):
        return JSONResponse(
            status_code=409,
            content={"detail": str(exc)},
        )
        
        
    @app.exception_handler(InvalidDoctorUserException)
    async def invalid_doctor_user_exception_hanlder(request: Request, exc: InvalidDoctorUserException):
        return JSONResponse(
            status_code=400,
            content={"detail": str(exc)},
        )
        
        
    @app.exception_handler(PatientNotFoundException)
    async def patient_not_found_exception_handler(
        request: Request,
        exc: PatientNotFoundException,
    ):
        return JSONResponse(
            status_code=404,
            content={
                "detail": str(exc),
            },
        )


    @app.exception_handler(PatientAlreadyExistsException)
    async def patient_already_exists_exception_handler(
        request: Request,
        exc: PatientAlreadyExistsException,
    ):
        return JSONResponse(
            status_code=409,
            content={
                "detail": str(exc),
            },
        )


    @app.exception_handler(InvalidPatientUserException)
    async def invalid_patient_user_exception_handler(
        request: Request,
        exc: InvalidPatientUserException,
    ):
        return JSONResponse(
            status_code=400,
            content={
                "detail": str(exc),
            },
        )
            