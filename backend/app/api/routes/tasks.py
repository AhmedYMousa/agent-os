from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import TaskRepo
from app.schemas.tasks import TaskCreate, TaskRead

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, repo: TaskRepo):
    task = repo.get_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Not found")
    return TaskRead(
        description=task.description,
        status=task.status,
        created_at=task.created_at,
        completed_at=task.completed_at,
    )


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def post(request: TaskCreate, repo: TaskRepo):
    return repo.create(request.description, user_id=1)
