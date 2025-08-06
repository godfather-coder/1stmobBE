# schemas.py
from pydantic import BaseModel

class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int
    description: str

class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    description: str