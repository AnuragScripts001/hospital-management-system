from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.auth import EmailAlreadyExistsException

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