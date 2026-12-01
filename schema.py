from pydantic import BaseModel, ConfigDict


class BookBase(BaseModel):
    title: str
    author: str
    year: int
    available: bool = True


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: str
    author: str
    year: int
    available: bool


class BookResponse(BookBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
