from datetime import UTC, datetime

from sqlalchemy import DateTime, String, ForeignKey

from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column


class TaskExecution(Base):
    __tablename__ = "tasks_execution"
    id: Mapped[int] = mapped_column(primary_key=True)
    task_id: Mapped[int] = mapped_column(ForeignKey("tasks.id"), index=True)
    status: Mapped[str] = mapped_column(String(50))
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    completed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    error_message: Mapped[str] = mapped_column(String)
