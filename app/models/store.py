from typing import List

from sqlalchemy import Boolean, Float, ForeignKey, Integer, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

class DarkStore(Base):
    __tablename__ = "dark_stores"

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name : Mapped[str] = mapped_column(String(100), nullable=False)
    city : Mapped[str] = mapped_column(String(100), nullable=False)
    latitude : Mapped[float] = mapped_column(Float, nullable=False)
    longitude : Mapped[float] = mapped_column(Float, nullable=False)
    service_radius_km : Mapped[float] = mapped_column(Float, default=3.0, nullable=False)
    is_active : Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    inventory_items : Mapped[List["StoreInventory"]] = relationship(back_populates="store",cascade="all, delete-orphan")

class StoreInventory(Base):
    __tablename__ = "store_inventory"
    __table_args__ = (
        UniqueConstraint("dark_store_id", "product_id", name="uq_store_product"),
    )

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    dark_store_id : Mapped[int] = mapped_column(ForeignKey("dark_stores.id", ondelete="CASCADE"), nullable=False)
    product_id : Mapped[int] = mapped_column(ForeignKey("products.id", ondelete="CASCADE"), nullable=False)
    stock_quantity : Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    selling_price : Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    store : Mapped["DarkStore"] = relationship(back_populates="inventory_items")
    product : Mapped["Product"] = relationship(back_populates="store_inventories")