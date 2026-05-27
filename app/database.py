import os
from motor.motor_asyncio import AsyncIOMotorClient

# Якщо запускаємо в докері — беремо URL з оточення, інакше — локальний
MONGO_URL = os.environ.get("MONGO_URL", "mongodb://mongo_admin:password@mongo_db:27017")

client = AsyncIOMotorClient(MONGO_URL)
# Назва бази даних згідно з ТЗ: books
db = client.books
collection = db.books_collection