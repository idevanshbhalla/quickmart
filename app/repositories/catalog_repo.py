from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.catalog import Category, Product
from app.models.store import DarkStore, StoreInventory


class CatalogRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_categories(self) -> list[Category]:
        result = await self.db.execute(select(Category))
        return list(result.scalars().all())

    async def get_active_dark_stores(self) -> list[DarkStore]:
        result = await self.db.execute(
            select(DarkStore).where(DarkStore.is_active.is_(True))
        )
        return list(result.scalars().all())

    async def get_store_inventory(
        self, dark_store_id: int, category_id: int | None = None
    ) -> list[StoreInventory]:
        stmt = (
            select(StoreInventory)
            .join(StoreInventory.product)
            .options(selectinload(StoreInventory.product))
            .where(
                StoreInventory.dark_store_id == dark_store_id,
                Product.is_active.is_(True),
            )
        )
        if category_id is not None:
            stmt = stmt.where(Product.category_id == category_id)

        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get_inventory_item(
        self, dark_store_id: int, product_id: int, lock_for_update: bool = False
    ) -> StoreInventory | None:
        stmt = select(StoreInventory).where(
            StoreInventory.dark_store_id == dark_store_id,
            StoreInventory.product_id == product_id,
        )
        if lock_for_update:
            stmt = stmt.with_for_update()

        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()