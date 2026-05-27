from fastapi import APIRouter, Query, HTTPException, status
from app.database import collection
from app.models import BookCreate, BookResponse, PaginatedBooksResponse
from bson import ObjectId
from typing import List

router = APIRouter()

# 1. Створення книги (POST /books)
@router.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate):
    book_dict = book.dict()
    result = await collection.insert_one(book_dict)
    
    # Повертаємо створену книгу разом з її новими id з бази
    return {**book_dict, "id": str(result.inserted_id)}

# 2. Отримання списку книг з Limit-Offset пагінацією (GET /books)
@router.get("/books", response_model=PaginatedBooksResponse)
async def get_books(
    limit: int = Query(10, ge=1),
    offset: int = Query(0, ge=0)
):
    # Використовуємо асинхронний курсор motor: skip відповідає за offset, limit — за кількість
    cursor = collection.find().skip(offset).limit(limit)
    books_data = await cursor.to_list(length=limit)
    
    # Форматуємо дані: перетворюємо ObjectId в рядок для поля id
    formatted_books = []
    for book in books_data:
        formatted_books.append({
            "id": str(book["_id"]),
            "title": book["title"],
            "author": book["author"],
            "year": book.get("year")
        })
        
    return {
        "books": formatted_books,
        "limit": limit,
        "offset": offset
    }

# 3. Видалення книги за її ID (DELETE /books/{id})
@router.delete("/books/{book_id}", status_code=status.HTTP_200_OK)
async def delete_book(book_id: str):
    if not ObjectId.is_valid(book_id):
        raise HTTPException(status_code=400, detail="Некоректний формат ID")
        
    response = await collection.delete_one({"_id": ObjectId(book_id)})
    
    if response.deleted_count == 1:
        return {"message": "Книгу успішно видалено", "deleted_count": response.deleted_count}
        
    raise HTTPException(status_code=404, detail="Книгу не знайдено")