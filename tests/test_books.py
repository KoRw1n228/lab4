import pytest
from httpx import AsyncClient
from main import app

@pytest.mark.asyncio
async def test_create_and_get_books():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # 1. Додаємо книгу
        await ac.post("/books", json={"title": "Test Book", "author": "Tester", "year": 2024})
        
        # 2. Перевіряємо пагінацію
        response = await ac.get("/books?limit=1&offset=0")
        assert response.status_code == 200
        data = response.json()
        assert len(data["books"]) == 1
        assert data["books"][0]["title"] == "Test Book"