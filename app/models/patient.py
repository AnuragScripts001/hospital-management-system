from datetime import date
from decimal import Decimal

from sqlalchemy import (
    Date,
    ForeignKey,
    Numeric,
    String,
    Enum as SqlEnum,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db.base import Base
from app.db.base_model import BaseModel

from app.core.enums import (
    Gender,
    BloodGroup,
)


class Patient(Base, BaseModel):
    __tablename__ = "patients"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False,
    )

    date_of_birth: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    gender: Mapped[Gender] = mapped_column(
        SqlEnum(Gender, name="gender_enum"),
        nullable=False,
    )

    blood_group: Mapped[BloodGroup] = mapped_column(
        SqlEnum(BloodGroup, name="blood_group_enum"),
        nullable=False,
    )

    height_cm: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )

    weight_kg: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )

    address: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    emergency_contact_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    emergency_contact_phone: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    user: Mapped["User"] = relationship(
        back_populates="patient",
    )

    def __repr__(self):
        return (
            f"<Patient(id={self.id}, "
            f"user_id={self.user_id})>"
        )