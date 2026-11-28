# Blogging Platform API

RESTful API для управления постами личного блога, реализованный на **Python** с использованием **FastAPI**, **SQLAlchemy**, **Pydantic v2** и **SQLite** по спецификации [roadmap.sh/projects/blogging-platform-api](https://roadmap.sh/projects/blogging-platform-api).

---

## Возможности

- **Полный CRUD для постов:** создание, получение списка, получение одного поста, обновление и удаление.
- **Поиск по постам:** фильтрация через query-параметр `term` по полям `title`, `content` и `category` (`ILIKE`).
- **Валидация и сериализация данных:** DTO-схемы на Pydantic v2 (`PostCreate`, `PostUpdate`, `PostResponse`) с сериализацией временных меток в `createdAt` и `updatedAt`.
- **Работа с БД:** SQLAlchemy ORM + SQLite (`blog.db` создаётся автоматически при запуске), управление сессиями через Dependency Injection (`Depends(get_db)`), хранение списка тегов в JSON-колонке.
- **Автодокументация API:** интерактивный Swagger UI (`/docs`) и ReDoc (`/redoc`).

---

## Стек технологий

- **Python 3.10+**
- **FastAPI** + **Uvicorn**
- **SQLAlchemy** + **SQLite**
- **Pydantic v2**
- **Pytest** + **httpx** (`TestClient`)
- **OpenAPI / Swagger**

---

## Структура проекта

- `main.py` — точка входа FastAPI-приложения и обработчики HTTP-эндпоинтов.
- `models.py` — ORM-модель `Post` (таблица `posts` в SQLite).
- `schemas.py` — Pydantic-схемы запросов и ответов (`PostBase`, `PostCreate`, `PostUpdate`, `PostResponse`).
- `database.py` — настройка подключения к SQLite, фабрика сессий `SessionLocal` и генератор `get_db`.
- `tests/` — интеграционные API-тесты (`conftest.py`, `test_posts.py`) на изолированной in-memory SQLite БД.
- `requirements.txt` — зависимости проекта.
- `TZ.md` — техническое задание проекта.

---

## Установка и запуск

1. Клонируйте репозиторий и перейдите в папку проекта:

```bash
git clone https://github.com/vladislavwrr/Blogging-Platform-API.git
cd Blogging-Platform-API
```

2. Создайте и активируйте виртуальное окружение:

```bash
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate
```

3. Установите зависимости:

```bash
pip install -r requirements.txt
```

4. Запустите сервер разработки:

```bash
uvicorn main:app --reload
```

После запуска сервис доступен по адресу `http://127.0.0.1:8000`, а интерактивная документация Swagger UI — по адресу `http://127.0.0.1:8000/docs`.

---

## Эндпоинты API

| Метод | Путь | Описание | Коды ответов |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Проверка работоспособности API | `200 OK` |
| `POST` | `/posts` | Создать новый пост | `201 Created`, `422 Unprocessable Entity` |
| `GET` | `/posts` | Получить список всех постов (опционально `?term=<запрос>`) | `200 OK` |
| `GET` | `/posts/{post_id}` | Получить пост по ID | `200 OK`, `404 Not Found` |
| `PUT` | `/posts/{post_id}` | Обновить пост по ID | `200 OK`, `404 Not Found`, `422 Unprocessable Entity` |
| `DELETE` | `/posts/{post_id}` | Удалить пост по ID | `204 No Content`, `404 Not Found` |

---

## Примеры запросов

### 1. Создание поста (`POST /posts`)

```bash
curl -X POST "http://127.0.0.1:8000/posts" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Blog Post",
    "content": "This is the content of my first blog post.",
    "category": "Technology",
    "tags": ["Tech", "Programming"]
  }'
```

Пример ответа (`201 Created`):

```json
{
  "title": "My First Blog Post",
  "content": "This is the content of my first blog post.",
  "category": "Technology",
  "tags": ["Tech", "Programming"],
  "id": 1,
  "createdAt": "2026-11-28T07:30:00.123456",
  "updatedAt": "2026-11-28T07:30:00.123456"
}
```

### 2. Получение всех постов и поиск (`GET /posts`)

```bash
# Все посты
curl "http://127.0.0.1:8000/posts"

# Поиск по заголовку, тексту или категории
curl "http://127.0.0.1:8000/posts?term=tech"
```

### 3. Получение одного поста (`GET /posts/{post_id}`)

```bash
curl "http://127.0.0.1:8000/posts/1"
```

### 4. Обновление поста (`PUT /posts/{post_id}`)

```bash
curl -X PUT "http://127.0.0.1:8000/posts/1" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My Updated Blog Post",
    "content": "Updated content.",
    "category": "Technology",
    "tags": ["Tech", "FastAPI"]
  }'
```

### 5. Удаление поста (`DELETE /posts/{post_id}`)

```bash
curl -X DELETE "http://127.0.0.1:8000/posts/1"
```

---

## Запуск тестов

Интеграционные тесты проверяют CRUD-операции, поиск по `term`, коды `404` и негативные сценарии валидации (`422`) с использованием изолированной БД SQLite в памяти (`sqlite:///:memory:`).

```bash
pytest -v
```
