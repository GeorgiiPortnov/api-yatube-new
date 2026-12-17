# Yatube API

## Описание проекта

Yatube API — REST API социальной сети для публикации постов, комментариев
и группировки публикаций по тематическим сообществам. Проект реализован
на Django + Django REST Framework и предназначен для использования
в качестве бэкенда мобильного или веб-клиента.

Возможности:

- публикация, редактирование и удаление постов;
- комментирование постов;
- привязка постов к группам (сообществам);
- аутентификация по токену (`TokenAuthentication`);
- разграничение прав: анонимный пользователь читает, авторизованный — создаёт,
  автор — редактирует и удаляет свои объекты.

Стек: Python 3.9+, Django 3.2, Django REST Framework, SQLite (по умолчанию).

## Развёртывание

### 1. Клонировать репозиторий

```bash
git clone <url-репозитория>
cd api-yatube-new/yatube_api
```

### 2. Создать и активировать виртуальное окружение

```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Применить миграции

```bash
python manage.py migrate
```

### 5. (Опционально) Создать суперпользователя

```bash
python manage.py createsuperuser
```

### 6. Запустить сервер разработки

```bash
python manage.py runserver
```

API будет доступно по адресу `http://127.0.0.1:8000/api/v1/`,
админка — `http://127.0.0.1:8000/admin/`.

## Аутентификация

Получение токена:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/api-token-auth/ \
  -d "username=<username>&password=<password>"
```

Ответ:

```json
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}
```

Далее токен передаётся в заголовке:

```
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

## Эндпоинты API

| Метод | URL | Доступ | Описание |
|-------|-----|--------|----------|
| GET | `/api/v1/posts/` | все | Список постов |
| POST | `/api/v1/posts/` | авторизованные | Создать пост |
| GET | `/api/v1/posts/{id}/` | все | Пост по id |
| PUT / PATCH | `/api/v1/posts/{id}/` | автор | Редактировать пост |
| DELETE | `/api/v1/posts/{id}/` | автор | Удалить пост |
| GET | `/api/v1/posts/{post_id}/comments/` | все | Комментарии поста |
| POST | `/api/v1/posts/{post_id}/comments/` | авторизованные | Добавить комментарий |
| GET | `/api/v1/posts/{post_id}/comments/{id}/` | все | Комментарий по id |
| PUT / PATCH | `/api/v1/posts/{post_id}/comments/{id}/` | автор | Редактировать комментарий |
| DELETE | `/api/v1/posts/{post_id}/comments/{id}/` | автор | Удалить комментарий |
| GET | `/api/v1/groups/` | все | Список групп |
| POST | `/api/v1/api-token-auth/` | — | Получить токен |


## Примеры запросов и ответов

### Получить список постов

```bash
curl http://127.0.0.1:8000/api/v1/posts/
```

Ответ `200 OK`:

```json
[
  {
    "id": 1,
    "text": "Первый пост",
    "pub_date": "2024-01-15T12:00:00Z",
    "author": "username",
    "image": null,
    "group": 1
  }
]
```

### Создать пост

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"text": "Новый пост", "group": 1}'
```

Ответ `201 Created`:

```json
{
  "id": 2,
  "text": "Новый пост",
  "pub_date": "2024-01-15T12:05:00Z",
  "author": "username",
  "image": null,
  "group": 1
}
```

### Добавить комментарий

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts/1/comments/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"text": "Отличный пост!"}'
```

Ответ `201 Created`:

```json
{
  "id": 1,
  "text": "Отличный пост!",
  "author": "username",
  "post": 1,
  "created": "2024-01-15T12:10:00Z"
}
```

### Получить список групп

```bash
curl http://127.0.0.1:8000/api/v1/groups/
```

Ответ `200 OK`:

```json
[
  {
    "id": 1,
    "title": "Python",
    "slug": "python",
    "description": "Всё о Python"
  }
]
```

### Ошибка валидации

Запрос:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts/ \
  -H "Authorization: Token <token>" \
  -H "Content-Type: application/json" \
  -d '{"text": ""}'
```

Ответ `400 Bad Request`:

```json
{
  "text": ["This field may not be blank."]
}
```

### Ошибка авторизации

Запрос без токена на создание поста:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts/ \
  -H "Content-Type: application/json" \
  -d '{"text": "Новый пост"}'
```

Ответ `401 Unauthorized`:

```json
{
  "detail": "Authentication credentials were not provided."
}
```

## Автор

**Георгий Портнов** — студент курса «Python-разработчик» Яндекс Практикума.

- GitHub: https://github.com/GeorgiiPortnov
- Email: <georgii_portnov@mail.ru>
