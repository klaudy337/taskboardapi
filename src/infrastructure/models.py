from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from src.domain.clock import timenow
from uuid import UUID, uuid4
from sqlalchemy import Uuid, String, DateTime
from datetime import datetime

class Base(DeclarativeBase):...

class UsersModel(Base):
    __tablename__ = 'users'
    user_id: Mapped[UUID] = mapped_column(Uuid, default=uuid4, primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    display_name: Mapped[str] = mapped_column(String(80))
    password_hash: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime, default= timenow)

class SessionsModel(Base):...

class ProjectModel(Base):...

class ProjectMembersModel(Base):...

class TasksModel(Base):...

class CommentsModel(Base):...