from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.auth import EmailAlreadyExistsException
from app.exceptions.auth import InvalidCredentialsExceptions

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



    @app.exception_handler(InvalidCredentialsExceptions)
    async def invalid_credentials_exception_handler(
        request: Request,
        exc: InvalidCredentialsExceptions,
    ):
        return JSONResponse(
            status_code=401,
            content={
                "detail": str(exc),
            },
        )