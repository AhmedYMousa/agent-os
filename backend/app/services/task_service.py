


from fastapi import HTTPException

from app.models.task import Task
from app.models.task_execution import TaskExecution
from app.repositories.task_repository import TaskRepository
from app.schemas.task_execution import TaskExecutionRead


class TaskService:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def get_all(self, page_index: int = 1, page_size: int = 10) -> list[Task]:
        tasks = self.repo.get_all(page_index, page_size)
        return tasks

    def get_task(self, task_id: int) -> Task:
        task = self.repo.get_by_id(task_id)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    def get_task_execution(self, task_id:int)-> list[TaskExecution]:
        return self.repo.get_executions(task_id)