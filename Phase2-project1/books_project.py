"""
Mini Project: Books CRUD API (BEGINNER)
Concepts used:
- GET, POST, PUT, DELETE
- Path Parameters
- Query Parameters
- Simple filtering
- No async (intentionally)
"""

from fastapi import FastAPI, Body

app = FastAPI()
# ---------------------------
# Fake database (list of dicts)
# ---------------------------
BOOKS = [
    {"title": "Title One", "author": "Author One", "category": "science"},
    {"title": "Title Two", "author": "Author Two", "category": "science"},
    {"title": "Title Three", "author": "Author Three", "category": "history"},
    {"title": "Title Four", "author": "Author Four", "category": "math"},
]

# ---------------------------
# 1️⃣ READ: Get all books
# ---------------------------
@app.get("/books")
def get_all_books():
    """
    Returns all books
    """
    return BOOKS

# ---------------------------
# 2️⃣ READ: Get book by title (Path Parameter)
# ---------------------------
@app.get("/books/{book_title}")
def get_book_by_title(book_title: str):
    """
    Path parameter example
    Case-insensitive search using casefold()
    """
    for book in BOOKS:
        if book["title"].casefold() == book_title.casefold():
            return book

    return {"message": "Book not found"}


# ---------------------------
# 3️⃣ FILTER: Get books by category (Query Parameter)
# ---------------------------
@app.get("/books/category/")
def get_books_by_category(category: str):
    """
    Query parameter example
    /books/category/?category=math
    """
    result = []

    for book in BOOKS:
        if book["category"].casefold() == category.casefold():
            result.append(book)

    return result

# ---------------------------
# 4️⃣ CREATE: Add a new book (Request Body)
# ---------------------------
@app.post("/books")
def add_book(new_book: dict = Body()):
    """
    Create a new book
    Expects JSON body with title, author, category
    """
    BOOKS.append(new_book)
    return {"message": "Book added successfully", "book": new_book}

# ---------------------------
# 5️⃣ UPDATE: upadate fullbook 
# ---------------------------
@app.put("/books")
def update_book(updated_book: dict = Body()):
    """
    Update a book
    Expects JSON body with title, author, category
    """
    for index, book in enumerate(BOOKS):
        if book["title"].casefold() == updated_book["title"].casefold():
            BOOKS[index] = updated_book
            return {"message": "Book updated successfully", "book": updated_book}

    return {"message": "Book not found"}

# ---------------------------
# 6️⃣ DELETE: delete a book by title (Path Parameter)
# ---------------------------
@app.delete("/books/{book_title}")
def delete_book(book_title: str):
    """
    Delete a book by title
    """
    for index, book in enumerate(BOOKS):
        if book["title"].casefold() == book_title.casefold():
            deleted_book = BOOKS.pop(index)
            return {"message": "Book deleted successfully", "book": deleted_book}

    return {"message": "Book not found"}
