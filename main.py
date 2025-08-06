# main.py
from db import database, metadata, engine
from crud import get_book_by_id, create_book, update_book, delete_book
from schemas import Book, BookCreate
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from crud import get_all_books

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create DB schema
metadata.create_all(engine)


@app.on_event("startup")
async def startup():
    await database.connect()


@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()


@app.get("/books/{book_id}", response_model=Book)
async def read_book(book_id: int):
    return await get_book_by_id(book_id)


@app.post("/books", response_model=Book)
async def add_book(book: BookCreate):
    return await create_book(book)


@app.put("/books/{book_id}", response_model=Book)
async def update_existing_book(book_id: int, book: BookCreate):
    return await update_book(book_id, book)


@app.delete("/books/{book_id}")
async def delete_existing_book(book_id: int):
    await delete_book(book_id)
    return {"detail": f"Book with ID {book_id} deleted successfully."}


@app.get("/books", response_model=List[Book])
async def read_all_books():
    return await get_all_books()
