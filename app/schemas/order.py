from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
from app.schemas.catalog import ProductResponse


class CartItemCreate(BaseModel):
    product_id : int
    quantity : int = Field(default=1, ge=1, le=20)

class CartItemUpdate(BaseModel):
    quantity : int = Field(...,ge=0, le=20)

class CartItemResponse(BaseModel):
    id : int
    product_id : int
    quantity : int
    product : ProductResponse

    model_config = ConfigDict(from_attributes=True)

class CartResponse(BaseModel):
    id : int
    user_id : int
    dark_store_id : int | None = None
    items : list[CartItemResponse] = []
    total_amount : Decimal = Decimal("0.00")

    model_config = ConfigDict(from_attributes=True)

class OrderCreate(BaseModel):
    address_id : int
    payment_method : str = Field(default="UPI", examples=["UPI", "COD", "CARD"])

class OrderItemResponse(BaseModel):
    id : int
    product_id : int
    quantity : int
    unit_price : Decimal

    model_config = ConfigDict(from_attributes=True)

class DeliveryResponse(BaseModel):
    id : int
    rider_name : str | None = None
    rider_phone : str | None = None
    status : str
    estimated_arrival : datetime | None = None
    delivered_at : datetime | None = None

    model_config = ConfigDict(from_attributes=True)

class OrderResponse(BaseModel):
    id : int
    user_id : int
    dark_store_id : int
    address_id : int
    status : str
    total_amount : Decimal
    delivery_fees : Decimal
    created_at : datetime
    items : list[OrderItemResponse] = []
    delivery : DeliveryResponse | None = None

    model_config = ConfigDict(from_attributes=True) 