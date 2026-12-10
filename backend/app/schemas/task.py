from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    description: str
    status: str
    created_at: datetime
    completed_at: datetime | None


class TaskCreate(BaseModel):
    description: str = Field(min_length=1, max_length=2000)
