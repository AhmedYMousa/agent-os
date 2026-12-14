
from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import TaskServiceDep
from app.schemas.task import TaskCreate, TaskRead
from app.schemas.task_execution import TaskExecutionRead

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=list[TaskRead])
def get(service: TaskServiceDep):
    return service.get_all()


@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, service: TaskServiceDep):
    task = service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.get("/{task_id}/executions", response_model=list[TaskExecutionRead])
def get_task_execution(task_id: int, service: TaskServiceDep):
    task = service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    executions = service.get_task_execution(task.id)
    return executions


# @router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
# def post(request: TaskCreate, service: TaskServiceDep):
#     return service.create(request.description, user_id=1)


# @router.patch("/{task_id}", response_model=TaskRead)
# def update(task_id: int, status: str, service: TaskServiceDep):
#     service.update_status(task_id, status)
