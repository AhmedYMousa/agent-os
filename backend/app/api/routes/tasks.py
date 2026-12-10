from typing import List

from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import TaskRepo
from app.schemas.task import TaskCreate, TaskRead
from app.schemas.task_execution import TaskExecutionRead

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=List[TaskRead])
def get(repo: TaskRepo):
    return repo.get()


@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, repo: TaskRepo):
    task = repo.get_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.get("/{task_id}/execution", response_model=TaskExecutionRead)
def get_task_execution(task_id: int, repo: TaskRepo):
    task = repo.get_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    executions = repo.get_task_execution(task.id)
    return executions


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def post(request: TaskCreate, repo: TaskRepo):
    return repo.create(request.description, user_id=1)
