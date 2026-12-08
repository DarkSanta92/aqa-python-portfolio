from pydantic import BaseModel, Field


class LoginResponse(BaseModel):
    id: int
    username: str
    email: str
    firstName: str
    lastName: str
    accessToken: str = Field(min_length=10)


class ProductResponse(BaseModel):
    id: int
    title: str
    price: float = Field(gt=0)
    category: str
    stock: int = Field(ge=0)
