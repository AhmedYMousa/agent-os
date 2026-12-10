from datetime import datetime

from pydantic import BaseModel, ConfigDict


class TaskExecutionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    task_id: int
    status: str
    started_at: datetime
    completed_at: datetime | None
    error_message: str | None
