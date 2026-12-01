from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class CategoryCreate(BaseModel):
    name : str = Field(...,max_length=100)
    slug : str = Field(...,max_length=120)
    image_url : str | None = None


class CategoryResponse(CategoryCreate):
    id :int

    model_config = ConfigDict(from_attributes=True)


class ProductCreate(BaseModel):
    category_id : int
    name : str = Field(...,max_length=200)
    description : str | None = None
    price : Decimal = Field(..., gt=0)
    unit : str = Field(..., examples=["500 ml", "1 kg", "1 pack"])
    image_url : str | None = None


class ProductResponse(ProductCreate):
    id : int
    is_active : bool

    model_config = ConfigDict(from_attributes=True)

class DarkStoreCreate(BaseModel):
    name : str
    address : str
    latitude : float
    longitude : float
    service_radius_km : float = 3.0 

class DarkStoreResponse(DarkStoreCreate):
    id : int
    is_active : bool

    model_config = ConfigDict(from_attributes=True)

class StoreProductResponse(BaseModel):
    product : ProductResponse
    stock_quantity : int
    is_available : bool

    model_config = ConfigDict(from_attributes=True)