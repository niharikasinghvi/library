from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Library API")


class Book(BaseModel):
    name: str
    year: int
    author: str


books: list[Book] = [
    Book(name="The Great Gatsby", year=1925, author="F. Scott Fitzgerald"),
    Book(name="To Kill a Mockingbird", year=1960, author="Harper Lee"),
    Book(name="1984", year=1949, author="George Orwell"),
]


@app.get("/books", response_model=list[Book])
def get_books():
    return books


@app.post("/books", response_model=Book, status_code=201)
def add_book(book: Book):
    books.append(book)
    return book
