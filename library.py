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


@app.delete("/books/{book_name}", response_model=Book)
def buy_book(book_name: str):
    for i, book in enumerate(books):
        if book.name.lower() == book_name.lower():
            return books.pop(i)
    raise HTTPException(status_code=404, detail=f"Book '{book_name}' not found")


@app.patch("/books/{book_name}/year", response_model=Book)
def update_edition(book_name: str, year: int):
    for book in books:
        if book.name.lower() == book_name.lower():
            book.year = year
            return book
    raise HTTPException(status_code=404, detail=f"Book '{book_name}' not found")


@app.get("/books/{book_name}/reviews", summary="Get reviews for a book", tags=["Books"])
def get_reviews(book_name: str):
    return {
        "book": book_name,
        "reviews": [
            {"user": "alice", "rating": 5, "comment": "loved it"},
            {"user": "bob", "rating": 3, "comment": "it was ok"},
        ],
    }
