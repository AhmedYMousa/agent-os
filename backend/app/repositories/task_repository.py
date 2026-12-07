from sqlalchemy.orm import Session

from app.models.task import Task
from app.models.user import User


class TaskRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, task_id: int) -> Task | None:
        return self.session.get(Task, task_id)

    def create(self, description: str, user_id: int) -> Task:
        task = Task(description=description,
                    user_id=user_id, status="pending")
        self.session.add(task)
        self.session.flush()
        return task

    def delete(self, Task: Task) -> None:
        self.session.delete(Task)
