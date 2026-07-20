from sqlalchemy.orm import Session, sessionmaker

from app.core.database import engine

# Session Factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


# Database Dependency
def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()