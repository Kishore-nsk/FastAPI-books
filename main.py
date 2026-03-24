from typing import List, Optional
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Book(BaseModel):
    id: Optional[UUID] = uuid4()
    title: str
    author: str
    description: Optional[str] = None


books_db: List[Book] = []


@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.post("/books/", response_model=Book)
async def create_book(book: Book):
    books_db.append(book)
    return book


@app.get("/books/", response_model=List[Book])
async def read_books():
    return books_db


@app.get("/books/{book_id}", response_model=Book)
async def read_book(book_id: UUID):
    for book in books_db:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.put("/books/{book_id}", response_model=Book)
async def update_book(book_id: UUID, book: Book):
    for index, stored_book in enumerate(books_db):
        if stored_book.id == book_id:
            books_db[index] = book
            return book

    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{book_id}", response_model=Book)
async def remove_book(book_id: UUID):
    for index, book in enumerate(books_db):
        if book.id == book_id:
            return books_db.pop(index)
    raise HTTPException(status_code=404, detail="Book not found")
