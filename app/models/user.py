from datetime import datetime
from typing import List, Optional

from sqlalchemy import DateTime, Float, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

#USER CLASS

class User(Base):
    __tablename__ = "users"

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    full_name : Mapped[str] =mapped_column(String(100), nullable=False)
    email : Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=True)
    phone : Mapped[str] = mapped_column(String(15), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(20), default="customer", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    addresses : Mapped[List["Address"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )

#ADDRESS CLASS

class Address(Base):
    __tablename__ = "addresses"

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id : Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    label : Mapped[str] = mapped_column(String(50), default="Home")
    address_line : Mapped[str] = mapped_column(String(255), nullable=False)
    city : Mapped[str] = mapped_column(String(100), nullable=False)
    pincode : Mapped[str] = mapped_column(String(10), nullable=False)
    latitude: Mapped[Optional[Float]] = mapped_column(Float, nullable=True)
    longitude: Mapped[Optional[Float]] = mapped_column(Float, nullable=True)

    user: Mapped["User"] = relationship(back_populates="addresses")
    