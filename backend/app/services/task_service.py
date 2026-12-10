

from fastapi import HTTPException

from app.api.dependencies import TaskRepo
from app.models.task import Task
from sqlalchemy.orm import Session


class TaskService:
    def __init__(self, session: Session):
        self.session = session

    def get_task(self, task_id: int, repo: TaskRepo) -> Task:
        task = repo.get_by_id(task_id)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
