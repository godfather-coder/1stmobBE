# crud.py
from db import database
from models import books
from fastapi import HTTPException
from schemas import Book, BookCreate
from typing import List
from schemas import Book


async def get_book_by_id(book_id: int) -> Book:
    query = books.select().where(books.c.id == book_id)
    result = await database.fetch_one(query)
    if result is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return result


async def create_book(book: BookCreate) -> Book:
    query = books.insert().values(
        title=book.title,
        author=book.author,
        year=book.year,
        description=book.description
    )
    book_id = await database.execute(query)
    return Book(id=book_id, **book.dict())


async def update_book(book_id: int, book: BookCreate) -> Book:
    existing = await get_book_by_id(book_id)  # will raise 404 if not found
    query = books.update().where(books.c.id == book_id).values(
        title=book.title,
        author=book.author,
        year=book.year,
        description=book.description
    )
    await database.execute(query)
    return Book(id=book_id, **book.dict())


async def delete_book(book_id: int):
    existing = await get_book_by_id(book_id)
    query = books.delete().where(books.c.id == book_id)
    await database.execute(query)



async def get_all_books() -> List[Book]:
    query = books.select()
    results = await database.fetch_all(query)
    return [Book(**dict(row)) for row in results]
