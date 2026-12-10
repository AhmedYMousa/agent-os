from sqlalchemy import String

from app.models.base import Base

from sqlalchemy.orm import mapped_column, Mapped


class Agent(Base):
    __tablename__ = "agents"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    role: Mapped[str] = mapped_column(String(50))
    description: Mapped[str] = mapped_column(String)
    status: Mapped[str] = mapped_column(String(50))
