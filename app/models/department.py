from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.base_model import BaseModel



class Department(Base, BaseModel):
    __tablename__ = "departments"

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True,
    )

    doctors: Mapped[list["Doctor"]] = relationship(
        back_populates="department"
    )

    def __repr__(self) -> str:
        return f"<Department(id={self.id}, name='{self.name}')>"