from typing import List

from sqlalchemy.orm import Session

from app.models.task import Task
from app.models.user import User
from app.models.task_execution import TaskExecution
from sqlalchemy import select


class TaskRepository:
    def __init__(self, session: Session):
        self.session = session

    def get(self, skip: int = 0, limit: int = 10) -> List[Task]:
        stmt = select(Task).offset(skip).limit(limit)
        return list(self.session.scalars(stmt).all())

    def get_by_id(self, task_id: int) -> Task | None:
        return self.session.get(Task, task_id)

    def create(self, description: str, user_id: int) -> Task:
        task = Task(description=description, user_id=user_id, status="pending")

        self.session.add(task)
        self.session.flush()
        return task

    def delete(self, task: Task) -> None:
        self.session.delete(task)

    def get_task_execution(self, task_id: int) -> List[TaskExecution]:
        stmt = select(TaskExecution).where(TaskExecution.task_id == task_id)
        return list(self.session.scalars(stmt).all())
