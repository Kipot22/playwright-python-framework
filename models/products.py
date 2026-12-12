from pydantic import BaseModel, ConfigDict

class UserType(BaseModel):
    usertype: str

class Category(BaseModel):
    usertype: UserType
    category: str

class Product(BaseModel):
    model_config = ConfigDict(strict=True)

    id : int
    name : str
    price : str
    brand : str
    category : Category

class ProductsListResponse(BaseModel):
    responseCode: int
    products: list[Product]