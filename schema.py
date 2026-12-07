from pydantic import BaseModel, ConfigDict


class WarehouseBase(BaseModel):
    name: str
    code: str
    location: int


class WarehouseCreate(WarehouseBase):
    name: str
    code: str
    location: int


class WarehouseResponse(WarehouseBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class BookUpdate(BaseModel):
    title: str
    author: str
    year: int
    available: bool
