from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from enum import Enum
from app.models.agent import Agent
from app.models.base import Base


class TaskExecution(Base):
    __tablename__ = "tasks_execution"
    id: Mapped[int] = mapped_column(primary_key=True)
    task_id: Mapped[int] = mapped_column(ForeignKey("tasks.id"), index=True)
    status: Mapped[str] = mapped_column(String(50))
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    completed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=True)
    error_message: Mapped[str] = mapped_column(String, nullable=True)
    agent_id: Mapped[int] = mapped_column(ForeignKey("agents.id"))
    agent: Mapped[Agent] = relationship()


class ExecutionStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
