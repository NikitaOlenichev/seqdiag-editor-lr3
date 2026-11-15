"""Точка входа: REST-интерфейс редактора диаграмм последовательности."""
from fastapi import FastAPI

from app.db import Base, engine
from app.routers import editing, exchange, validation

app = FastAPI(title="Редактор диаграмм последовательности",
              description="REST-интерфейс ЛР№3 (вариант 9): Т1 — редактирование, Т2 — валидация, Т3 — экспорт/импорт PlantUML.",
              version="0.3.0")
Base.metadata.create_all(engine)
app.include_router(editing.router)
app.include_router(validation.router)
app.include_router(exchange.router)


@app.get("/health", tags=["служебное"])
def health():
    return {"status": "ok"}
