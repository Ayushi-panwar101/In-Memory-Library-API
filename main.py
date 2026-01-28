from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List

app = FastAPI(title="In-Memory Library API")

# --------------------
# Book Model
# --------------------
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

# --------------------
# In-Memory Storage
# --------------------
library: Dict[int, Book] = {}

# --------------------
# POST /books
# --------------------
@app.post("/books", response_model=Book)
def add_book(book: Book):
    if book.id in library:
        raise HTTPException(status_code=400, detail="Book with this ID already exists")
    library[book.id] = book
    return book

# --------------------
# ✅ MOVE THIS UP
# GET /books/search?year=2024
# --------------------
@app.get("/books/search", response_model=List[Book])
def search_books(year: int):
    return [book for book in library.values() if book.year == year]

# --------------------
# GET /books/{id}
# --------------------
@app.get("/books/{id}", response_model=Book)
def get_book(id: int):
    if id not in library:
        raise HTTPException(status_code=404, detail="Book not found")
    return library[id]

# --------------------
# DELETE /books/{id}
# --------------------
@app.delete("/books/{id}")
def delete_book(id: int):
    if id not in library:
        raise HTTPException(status_code=404, detail="Book not found")
    del library[id]
    return {"message": "Book deleted successfully"}
