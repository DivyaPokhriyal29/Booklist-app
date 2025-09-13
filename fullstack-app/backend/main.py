from fastapi import FastAPI

app = FastAPI()

@app.get("/books")
def read_books():
    return [{"title": "Harry Potter"}, {"title": "Sherlock Holmes"}]

from fastapi import FastAPI

app = FastAPI()

@app.get("/books")
def read_books():
    return [{"title": "Harry Potter"}, {"title": "Sherlock Holmes"}]



from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Allow frontend to talk to backend (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Book model
class Book(BaseModel):
    title: str
    author: str
    isbn: str

# In-memory "database"
books: List[Book] = []

@app.get("/books", response_model=List[Book])
def get_books():
    return books

@app.post("/books", response_model=Book)
def add_book(book: Book):
    for b in books:
        if b.isbn == book.isbn:
            raise HTTPException(status_code=400, detail="Book already exists")
    books.append(book)
    return book

@app.delete("/books/{isbn}")
def delete_book(isbn: str):
    global books
    books = [b for b in books if b.isbn != isbn]
    return {"message": "Book deleted"}

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Define a model for the book
class Book(BaseModel):
    title: str
    author: str
    isbn: str

# In-memory list to store books
books = []

# GET endpoint to return all books
@app.get("/books")
def get_books():
    return books

# POST endpoint to add a new book
@app.post("/books")
def add_book(book: Book):
    books.append(book)
    return book
