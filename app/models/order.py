from datetime import datetime
from typing import List, Optional

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

class Order(Base):
    __tablename__ = "orders"

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id : Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    dark_store_id : Mapped[int] = mapped_column(ForeignKey("dark_stores.id", ondelete="RESTRICT"), nullable=False)
    address_id : Mapped[int] = mapped_column(ForeignKey("addresses.id", ondelete="RESTRICT"), nullable=False)

    subtotal : Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    delivery_fee : Mapped[float] = mapped_column(Numeric(10, 2), default=0.0, nullable=False)
    handling_fee : Mapped[float] = mapped_column(Numeric(10, 2), default=5.0, nullable=False)
    discount : Mapped[float] = mapped_column(Numeric(10, 2), default=0.0, nullable=False)
    total_amount: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    status : Mapped[str] = mapped_column(String(30), default="PLACED", nullable=False)
    created_at : Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    items : Mapped[List["OrderItem"]] = relationship(
        back_populates="order", cascade="all, delete-orphan"
    )
    delivery: Mapped[Optional["Delivery"]] = relationship(
        back_populates="order", uselist=False, cascade="all, delete-orphan"
    )

class OrderItem(Base):
    __tablename__ = "order_items"

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    order_id : Mapped[int] = mapped_column(ForeignKey("orders.id", ondelete="CASCADE"), nullable=False)
    product_id : Mapped[int] = mapped_column(ForeignKey("products.id", ondelete="RESTRICT"), nullable=False)
    quantity : Mapped[int] = mapped_column(Integer, nullable=False)
    unit_price : Mapped[float] = mapped_column(Numeric(10,2), nullable=False)

    order : Mapped["Order"] = relationship(back_populates="items")


class Delivery(Base):
    __tablename__ = "deliveries"

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    order_id : Mapped[int] = mapped_column(ForeignKey("orders.id", ondelete="CASCADE"), nullable=False)
    rider_id : Mapped[Optional[int]] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    delivery_status : Mapped[str] = mapped_column(String(30), default="PENDING", nullable=False)
    payment_status : Mapped[str] = mapped_column(String(20), default="PENDING", nullable=False)
    updated_at : Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    order : Mapped["Order"] = relationship(back_populates="delivery")
