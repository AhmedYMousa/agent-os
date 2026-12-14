
from sqlalchemy import delete, select, update
from sqlalchemy.orm import Session

from app.models.task import Task
from app.models.task_execution import TaskExecution


class TaskRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self, page_index: int = 1, page_size: int = 10) -> list[Task]:
        stmt = (
            select(Task)
            .offset((page_index - 1) * page_size)
            .limit(page_size)
        )
        return list(self.session.scalars(stmt).all())

    def get_by_id(self, task_id: int) -> Task | None:
        return self.session.get(Task, task_id)

    def create(self, description: str, user_id: int) -> Task:
        task = Task(description=description, user_id=user_id, status="pending")

        self.session.add(task)
        self.session.flush()
        return task

    def delete(self, task_id: int) -> bool:
        stmt = (
            delete(Task)
            .where(Task.id == task_id)
        )
        result = self.session.execute(stmt)
        return result.rowcount > 0

    def update_status(self, task_id: int, status: str) -> bool:
        stmt = (
            update(Task)
            .where(Task.id == task_id)
            .values(status=status)
        )
        result = self.session.execute(stmt)
        return result.rowcount > 0

    def get_executions(self, task_id: int) -> list[TaskExecution]:
        stmt = (
            select(TaskExecution)
            .where(TaskExecution.task_id == task_id)
        )
        return list(self.session.scalars(stmt).all())
