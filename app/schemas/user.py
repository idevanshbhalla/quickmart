from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class Token(BaseModel):
    access_token : str
    token_type : str = "bearer"

class TokenData(BaseModel):
    user_id : int | None = None

class AddressCreate(BaseModel):
    label : str = Field(..., examples= ["Home", "Work"])
    full_address : str
    city : str
    pincode : str = Field(..., min_length=6, max_length=10)
    latitude : float
    longitude : float
    is_default : bool = False

class AddressResponse(AddressCreate):
    id : int
    user_id : int

    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    full_name : str = Field(...,min_length=2, max_length=100)
    email: EmailStr
    phone : str = Field(...,min_length=10, max_length=15)
    password: str = Field(...,min_length=6)

class UserLogin(BaseModel):
    email : EmailStr
    password : str

class UserResponse(BaseModel):
    id : int
    full_name : str
    email : EmailStr
    phone : str
    is_active : bool
    created_at : datetime
    addresses : list[AddressResponse] = []

    model_config = ConfigDict(from_attributes=True)

