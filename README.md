# FastAPI Blog

A simple blog API built with FastAPI. You can create, read, update and delete posts, and add comments to them. The data is saved in a SQLite database.

## Built with

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite

## Project structure

```
fastapi-blog/
├── main.py            # the app and all the endpoints
├── models.py          # database tables, request and response data
└── requirements.txt   # packages the project needs
```

## Setup

1. Clone the project

   ```bash
   git clone https://github.com/devsahm/fastapi-blog.git
   cd fastapi-blog
   ```

2. Create a virtual environment and activate it

   ```bash
   python3 -m venv fastapi-env
   source fastapi-env/bin/activate
   ```

   On Windows, activate it with `fastapi-env\Scripts\activate`.

3. Install the packages

   ```bash
   pip install -r requirements.txt
   ```

4. Start the server

   ```bash
   uvicorn main:app --reload
   ```

The API runs on http://127.0.0.1:8000. The database file `blog.db` is created the first time you start the server.

## API docs

FastAPI generates a docs page where you can try every endpoint in the browser: http://127.0.0.1:8000/docs

## Endpoints

### Posts

| Method | URL | What it does |
|---|---|---|
| GET | `/posts` | List all posts, newest first |
| GET | `/posts/{id}` | Get one post |
| POST | `/posts` | Create a post |
| PUT | `/posts/{id}` | Update a post |
| DELETE | `/posts/{id}` | Delete a post and its comments |

### Comments

| Method | URL | What it does |
|---|---|---|
| GET | `/posts/{id}/comments` | List the comments on a post |
| POST | `/posts/{id}/comments` | Add a comment to a post |
| GET | `/comments/{id}` | Get one comment |
| PUT | `/comments/{id}` | Update a comment |
| DELETE | `/comments/{id}` | Delete a comment |

## Examples

Create a post:

```bash
curl -X POST http://127.0.0.1:8000/posts \
  -H "Content-Type: application/json" \
  -d '{"title": "My first post", "content": "Hello world", "author": "sahm"}'
```

Response:

```json
{
  "title": "My first post",
  "content": "Hello world",
  "author": "sahm",
  "id": 1,
  "created_at": "2026-12-21T10:30:00.123456"
}
```

Add a comment to it:

```bash
curl -X POST http://127.0.0.1:8000/posts/1/comments \
  -H "Content-Type: application/json" \
  -d '{"author": "ada", "text": "Nice post!"}'
```

## Errors

| Status | Meaning |
|---|---|
| 404 | The post or comment does not exist |
| 422 | The data sent is missing a field or has the wrong type |
