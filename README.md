# Глоссарий (REST, FastAPI, Swagger)

Выполнил: **Лебедев Иван**

## Задание: 
Cоздать REST-сервис «Глоссарий» с использованием **FastAPI**, обеспечить CRUD-операции, задействовать **Pydantic**, сгенерировать документацию через **Swagger**, использовать легковесную БД **SQLite**, а также контейнеризировать решение через **Docker**.

## Отчёт

## Возможности API

Глоссарий поддерживает следующие операции:

| Метод  | Путь | Описание |
| ------------- |:-------------:| :-------------:|
| **GET** | `/terms` | Получить список всех терминов |
| **GET** | `/terms/{keyword}` | Получить термин по ключевому слову |
| **POST** | `/terms` | Добавить новый термин |
| **PUT** | `/terms/{keyword}` | Обновить существующий термин |
| **DELETE** | `/terms/{keyword}` | Удалить термин |

## Дополнительно:

- Автоматическая документация:

    - Swagger UI → /docs

    - ReDoc → /redoc

- Автоматическое создание таблиц в БД при старте

- Статическая документация OpenAPI (опционально генерируется)

- Полная контейнеризация (Dockerfile)

## Запуск локально
### Установка зависимостей
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
### Запуск приложения
```
uvicorn app.main:app --reload
```
![Start_server](/images/start.png)

## Проверка работы API

Ниже приведены команды curl для тестирования сервиса.

### Добавить термин
```
curl -s -X POST "http://127.0.0.1:8000/terms" \
     -H "Content-Type: application/json" \
     -d '{"keyword":"API","definition":"Application Programming Interface"}' | jq
```
![POST](/images/post.png)

### Получить список терминов
```
curl -s http://127.0.0.1:8000/terms | jq
```
![GET](/images/get.png)

### Получить термин по ключу
```
curl -s http://127.0.0.1:8000/terms/API | jq
```
![GET key](/images/getkey.png)

### Обновить термин
```
curl -s -X PUT "http://127.0.0.1:8000/terms/API" \
     -H "Content-Type: application/json" \
     -d '{"definition":"Обновлённое описание"}' | jq
```
![PUT](/images/put.png)

### Удалить термин
```
curl -s -X DELETE "http://127.0.0.1:8000/terms/API"
```
![DELETE](/images/delete.png)

## Реализация

Сервис реализован с использованием **FastAPI** и **SQLModel/Pydantic**:

- **Модели и схемы**: `app/models.py` содержит модель `Term` (id, keyword, definition); `app/schemas.py` — Pydantic-схемы для валидации входных данных.

- **CRUD:** `app/crud.py` реализует операции:

    - `get_terms()` — получить все термины

    - `get_term_by_keyword(keyword)` — получить термин по ключу

    - `create_term(term: TermCreate)` — добавить термин

    - `update_term_by_keyword(keyword, term: TermUpdate)` — обновить термин

    - `delete_term_by_keyword(keyword)` — удалить термин

- **База данных**: SQLite (`./data/glossary.db`), таблица создаётся автоматически при старте через `SQLModel.metadata.create_all(engine)`.

- **API эндпоинты**: `app/main.py` подключает CRUD-операции к маршрутам FastAPI (`/terms`, `/terms/{keyword}`) и обеспечивает события `startup`.

- **Документация**: Swagger UI и ReDoc доступны автоматически через `/docs` и `/redoc`.

- **Контейнеризация**: Dockerfile позволяет собрать образ и запустить контейнер с монтированием volume для сохранения БД.


## Статическая документация из OpenAPI

Сохранить спецификацию:
```
curl http://127.0.0.1:8000/openapi.json -o openapi.json
```

Сгенерировать HTML:
```
npx redoc-cli bundle openapi.json -o docs/redoc-static.html
```