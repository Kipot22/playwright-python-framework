from pydantic import BaseModel, ConfigDict

class Brands(BaseModel):
    model_config = ConfigDict(strict=True)

    id: int
    brand: str

class BrandsListResponse(BaseModel):
    responseCode: int
    brands: list[Brands]