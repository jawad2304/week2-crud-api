from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(
    title="Task API",
    description="A simple CRUD API built using FastAPI for the FlyRank Backend Internship.",
    version="1.0"
)


# Request Models
class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: str
    done: bool


# In-memory database
tasks = [
    {"id": 1, "title": "Learn FastAPI", "done": False},
    {"id": 2, "title": "Complete FlyRank Assignment", "done": False},
    {"id": 3, "title": "Practice CRUD APIs", "done": True},
]


# Root
@app.get("/", summary="API Information")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


# Health Check
@app.get("/health", summary="Check API Health")
def health():
    return {
        "status": "ok"
    }


# Get All Tasks
@app.get("/tasks", summary="Get All Tasks")
def get_tasks():
    return tasks


# Get One Task
@app.get("/tasks/{task_id}", summary="Get Task by ID")
def get_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return task

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )


# Create Task
@app.post("/tasks", status_code=201, summary="Create a New Task")
def create_task(task: TaskCreate):

    title = task.title.strip()

    if not title:
        return JSONResponse(
            status_code=400,
            content={"error": "Title cannot be empty"}
        )

    new_task = {
        "id": len(tasks) + 1,
        "title": title,
        "done": False
    }

    tasks.append(new_task)

    return new_task


# Update Task
@app.put("/tasks/{task_id}", summary="Update an Existing Task")
def update_task(task_id: int, updated_task: TaskUpdate):

    for task in tasks:

        if task["id"] == task_id:

            if not updated_task.title.strip():
                return JSONResponse(
                    status_code=400,
                    content={"error": "Title cannot be empty"}
                )

            task["title"] = updated_task.title.strip()
            task["done"] = updated_task.done

            return task

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )


# Delete Task
@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a Task")
def delete_task(task_id: int):

    for task in tasks:

        if task["id"] == task_id:
            tasks.remove(task)
            return

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )