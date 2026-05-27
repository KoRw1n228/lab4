from pydantic import BaseModel, Field
from typing import Optional, List

class BookBase(BaseModel):
    title: str
    author: str
    year: Optional[int] = None

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: str

class PaginatedBooksResponse(BaseModel):
    books: List[BookResponse]
    limit: int
    offset: int