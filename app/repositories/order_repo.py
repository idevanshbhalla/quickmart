from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.cart import Cart, CartItem
from app.models.order import Delivery, Order, OrderItem


class OrderRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_or_create_cart(self, user_id: int) -> Cart:
        result = await self.db.execute(
            select(Cart)
            .options(selectinload(Cart.items).selectinload(CartItem.product))
            .where(Cart.user_id == user_id)
        )
        cart = result.scalar_one_or_none()
        if not cart:
            cart = Cart(user_id=user_id)
            self.db.add(cart)
            await self.db.commit()
            await self.db.refresh(cart)
        return cart

    async def clear_cart(self, cart_id: int) -> None:
        await self.db.execute(delete(CartItem).where(CartItem.cart_id == cart_id))

    async def create_order_record(
        self,
        order: Order,
        order_items: list[OrderItem],
        delivery: Delivery,
    ) -> Order:
        self.db.add(order)
        await self.db.flush()  # Generates order.id before inserting children

        for item in order_items:
            item.order_id = order.id
            self.db.add(item)

        delivery.order_id = order.id
        self.db.add(delivery)
        await self.db.flush()
        return order

    async def get_user_orders(self, user_id: int) -> list[Order]:
        result = await self.db.execute(
            select(Order)
            .options(selectinload(Order.items), selectinload(Order.delivery))
            .where(Order.user_id == user_id)
            .order_by(Order.created_at.desc())
        )
        return list(result.scalars().all())