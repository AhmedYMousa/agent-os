from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.repositories.task_repository import TaskRepository
from app.repositories.user_repository import UserRepository
from app.services.task_service import TaskService

DbSession = Annotated[Session, Depends(get_db)]


def get_task_repository(session: DbSession) -> TaskRepository:
    return TaskRepository(session)


def get_user_repository(session: DbSession) -> UserRepository:
    return UserRepository(session)


# Ready for DI
TaskRepositoryDep = Annotated[TaskRepository, Depends(get_task_repository)]
UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]


def get_task_service(repo: TaskRepositoryDep) -> TaskService:
    return TaskService(repo)


TaskServiceDep = Annotated[TaskService, Depends(get_task_service)]
