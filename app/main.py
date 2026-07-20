from fastapi import FastAPI
from app.api.v1.auth import router as auth_router
from app.core.config import settings
from app.core.logger import logger
from app.exceptions.handlers import register_exception_handlers


app = FastAPI(
    title="Hospital Management System API",
    version="1.0.0",
)

@app.get("/")
def root():
    return {
        "message": "Hospital Management API"
    }
    
app.include_router(auth_router,prefix="/api/v1",)


register_exception_handlers(app)

logger.info(f"Starting {settings.APP_NAME} in {'debug' if settings.DEBUG else 'production'} mode.")