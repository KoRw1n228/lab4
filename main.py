from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Library API with MongoDB")

# Підключаємо наші маршрути
app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI MongoDB Library"}