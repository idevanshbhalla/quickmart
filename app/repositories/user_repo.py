from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.user import Address, User
from app.schemas.user import AddressCreate

class UserRepositories:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_db(self, user_id : int) -> User | None:
        result = await self.db.execute(
            select(User).options(selectinload(User.addresses)).where(User.id == user_id)
        )
        return result.scalar_one_or_none()

    async def get_by_email(self, email : str) -> User | None:
        result = await self.db.execute(select(User).where(User.email ==email))
        return result.scalar_one_or_none()

    async def get_by_phone(self, phone : str) -> User | None:
        result = await self.db.execute(select(User).where(User.phone == phone))
        return result.scalar_one_or_none()

    async def create_user(
        self, full_name : str, email : str, phone : str, hashed_password : str) -> User :
        user = User(
            full_name = full_name,
            email = email,
            phone = phone,
            hashed_password = hashed_password,)
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def add_address(self, user_id : int, address_data : AddressCreate) -> Address:
        if address_data.is_default:
            await self.db.execute(
                update(Address).where(Address.user_id ==user_id).values(is_default=False)

            )

        address = Address(user_id = user_id, **address_data.model_dump())
        self.db.add(address)
        await self.db.commit()
        await self.db.refresh(address)
        return address

    async def get_address_by_id(self, address_id: int, user_id : int) -> Address | None:
        result = await self.db.execute(
            select(Address).where(
                Address.id == address_id, Address.user_id == user_id
            )
        )
        return result.scalar_one_or_none()
    