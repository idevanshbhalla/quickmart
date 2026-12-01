from typing import List, Optional

from sqlalchemy import ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

class Category(Base):
    __tablename__ = "categories"

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name : Mapped[str] = mapped_column(String(100), unique=True, nullable=True)
    slug : Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    image_url : Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    products : Mapped[List["Product"]] = relationship(back_populates="category")


class Product(Base):
    __tablename__ = "products"

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    category_id : Mapped[int] = mapped_column(ForeignKey("categories.id", ondelete="RESTRICT"), nullable=False)
    name : Mapped[str] = mapped_column(String(200), unique=True, index=True, nullable=False)
    brand : Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    unit : Mapped[str] = mapped_column(String(50), nullable=False)
    mrp : Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    description : Mapped[Optional[str]] = mapped_column(Text, nullable=False)
    image_url : Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    category : Mapped["Category"] = relationship(back_populates="products")
    store_inventories : Mapped[List["StoreInventory"]] = relationship(back_populates="product", cascade="all, delete-orphan")