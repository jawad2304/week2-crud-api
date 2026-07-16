# Task API

A simple CRUD API built using FastAPI as part of the FlyRank Backend Internship.

## Features

- Create tasks
- Read all tasks
- Read a task by ID
- Update tasks
- Delete tasks
- Swagger UI documentation

## Tech Stack

- Python 3.13
- FastAPI
- Uvicorn

## Installation

```bash
pip install fastapi uvicorn
```

## Run

```bash
python -m uvicorn main:app --reload
```

The API runs at:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | API Information |
| GET | /health | Health Check |
| GET | /tasks | Get All Tasks |
| GET | /tasks/{task_id} | Get Task by ID |
| POST | /tasks | Create Task |
| PUT | /tasks/{task_id} | Update Task |
| DELETE | /tasks/{task_id} | Delete Task |

## Sample Request

POST /tasks

```json
{
  "title": "Buy milk"
}
```

## Author

Jawad Ahammed