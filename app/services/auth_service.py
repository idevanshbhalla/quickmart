from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import create_access_token, hash_password, verify_password
from app.models.user import Address, User
from app.repositories.user_repo import UserRepositories
from app.schemas.user import AddressCreate, Token, UserCreate


class AuthService:
    def __init__(self, db: AsyncSession):
        self.repo = UserRepositories(db)

    async def register_user(self, payload : UserCreate) -> User :
        if await self.repo.get_by_email(payload.email):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Email is already registered",)
        if await self.repo.get_by_phone(payload.phone):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Phone number is already registered")

        hashed_pw = hash_password(payload.password)
        return await self.repo.create_user(full_name=payload.full_name,
                           email=payload.email,
                           phone=payload.phone,
                           hashed_password=hashed_pw)
    
    async def authenticate_user(self, email : str, password : str) -> Token:
        user = await self.repo.get_by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invaid email or password",
                headers={"WWW-Authentication" : "Bearer"}
            )

        access_token = create_access_token(data={"sub":str(user.id)})
        return Token(access_token=access_token)

    async def add_user_address(self, user_id : int, payload: AddressCreate) -> Address:
        return await self.repo.add_address(user_id=user_id, address_data=payload)