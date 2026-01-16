# Chat API

API для управления чатами и сообщениями на базе FastAPI и PostgreSQL.

## Стек технологий

- **FastAPI** - современный веб-фреймворк для создания API
- **PostgreSQL** - реляционная база данных
- **SQLAlchemy** - ORM для работы с БД
- **Alembic** - миграции базы данных
- **Pydantic** - валидация данных
- **Docker** - контейнеризация приложения

## Структура проекта

```
app/
├── main.py              # Точка входа FastAPI
├── core/
│   ├── config.py        # Настройки приложения
│   └── database.py      # Подключение к БД
├── models/              # SQLAlchemy модели
│   ├── chat.py
│   └── message.py
├── schemas/             # Pydantic схемы
│   ├── chat.py
│   └── message.py
├── api/                 # API роуты
│   └── chats.py
└── services/            # Бизнес-логика
    └── chat_service.py
tests/                   # Тесты
alembic/                 # Миграции БД
```

## Запуск проекта

### Предварительные требования

- Docker и docker-compose установлены
- Git

### Установка и запуск

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd chat_api_test
```

2. Создайте файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

3. Запустите проект через docker-compose:
```bash
docker-compose up --build
```

Приложение будет доступно по адресу: `http://localhost:8000`

Документация API доступна по адресу: `http://localhost:8000/docs`

## API Эндпоинты

### POST /chats/
Создание нового чата.

**Запрос:**
```json
{
  "title": "Название чата"
}
```

**Ответ:** 201 Created
```json
{
  "id": 1,
  "title": "Название чата",
  "created_at": "2024-01-01T12:00:00"
}
```

### POST /chats/{chat_id}/messages/
Добавление сообщения в чат.

**Запрос:**
```json
{
  "text": "Текст сообщения"
}
```

**Ответ:** 201 Created
```json
{
  "id": 1,
  "chat_id": 1,
  "text": "Текст сообщения",
  "created_at": "2024-01-01T12:00:00"
}
```

**Ошибка:** 404 Not Found - если чат не существует

### GET /chats/{chat_id}
Получение чата с сообщениями.

**Query параметры:**
- `limit` (опционально, по умолчанию 20, максимум 100) - количество сообщений

**Ответ:** 200 OK
```json
{
  "id": 1,
  "title": "Название чата",
  "created_at": "2024-01-01T12:00:00",
  "messages": [
    {
      "id": 1,
      "chat_id": 1,
      "text": "Текст сообщения",
      "created_at": "2024-01-01T12:00:00"
    }
  ]
}
```

**Ошибка:** 404 Not Found - если чат не существует

### DELETE /chats/{chat_id}
Удаление чата (вместе со всеми сообщениями).

**Ответ:** 204 No Content

**Ошибка:** 404 Not Found - если чат не существует

## Запуск тестов

Для запуска тестов выполните:

```bash
docker-compose exec web pytest
```

Или локально (если установлены зависимости):

```bash
pytest
```

## Миграции базы данных

При первом запуске необходимо создать начальную миграцию:

```bash
# Запустите контейнеры
docker-compose up -d db

# Дождитесь готовности БД, затем создайте миграцию
docker-compose exec web alembic revision --autogenerate -m "Initial migration: create chat and message tables"

# Примените миграцию
docker-compose exec web alembic upgrade head

# Запустите приложение
docker-compose up
```

При последующих запусках миграции применяются автоматически.

Для ручного управления миграциями:

```bash
# Создать новую миграцию
docker-compose exec web alembic revision --autogenerate -m "описание"

# Применить миграции
docker-compose exec web alembic upgrade head

# Откатить миграцию
docker-compose exec web alembic downgrade -1
```

## Особенности реализации

- Использование async/await для асинхронной работы с БД
- Каскадное удаление сообщений при удалении чата (на уровне БД и ORM)
- Валидация данных через Pydantic схемы
- Логирование операций создания и удаления чатов
- Обработка ошибок с явными HTTP статусами
