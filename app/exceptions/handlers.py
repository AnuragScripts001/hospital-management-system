from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.auth import (
    EmailAlreadyExistsException,
    InvalidCredentialsException,
    InvalidTokenException,
    UserInactiveException,
    PermissionDeniedException
)
from app.exceptions.department import DepartmentAlreadyExistsException, DepartmentNotFoundException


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