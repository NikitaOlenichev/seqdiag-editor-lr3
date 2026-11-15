# Редактор диаграмм последовательности — REST-интерфейс (ЛР№3, вариант 9)

Оленичев Н.Р., группа ИДБ-25-07.

## Запуск
```bash
docker compose up --build          # API: http://localhost:8000/docs
```
Без Docker:
```bash
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
pytest -q
```
