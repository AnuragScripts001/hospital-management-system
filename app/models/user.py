from datetime import datetime
from sqlalchemy import DateTime, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum as SqlEnum

from app.db.base import Base
from app.db.base_model import BaseModel
from app.core.enums import UserRole



class User(Base, BaseModel):
    __tablename__ = "users"
    
    first_name: Mapped[str] = mapped_column(
        String(100), nullable=False)
    
    last_name: Mapped[str] = mapped_column(
        String(100), nullable=False)
    
    email: Mapped[str] = mapped_column(
        String(255),
        unique = True,
        nullable = False,
        index = True
    )
    
    password_hash: Mapped[str] = mapped_column(
        String(255), nullable=False)
    
    phone: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False
    )

    role: Mapped[UserRole] = mapped_column(
    SqlEnum(UserRole, name="user_role"),
    nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    last_login: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    
    doctor: Mapped["Doctor"] = relationship(
        back_populates="user",
        uselist=False
    )
    
    patient: Mapped["Patient"] = relationship(
    back_populates="user",
    uselist=False,
)