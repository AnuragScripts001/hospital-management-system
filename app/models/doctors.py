from decimal import Decimal
from sqlalchemy import ForeignKey, Integer, Numeric, String

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.base_model import BaseModel
from app.models.user import User



class Doctor(Base, BaseModel):
    __tablename__ = "doctors"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False,
    )

    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.id"),
        nullable=False,
    )

    specialization: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    license_number: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    experience_years: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    consultation_fee: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    user: Mapped["User"] = relationship(
        back_populates="doctor"
    )

    department: Mapped["Department"] = relationship(
        back_populates="doctors"
    )

    def __repr__(self) -> str:
        return (
            f"<Doctor(id={self.id}, "
            f"specialization='{self.specialization}')>"
        )
