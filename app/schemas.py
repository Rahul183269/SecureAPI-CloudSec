
from pydantic import BaseModel, Field


class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=1, max_length=128)


class OrderCreate(BaseModel):
    item_name: str = Field(min_length=2, max_length=100)


class OrderResponse(BaseModel):
    id: int
    item_name: str
    owner_id: int

    model_config = {"from_attributes": True}
