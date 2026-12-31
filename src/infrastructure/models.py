from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from src.domain.clock import timenow
from uuid import UUID, uuid4
from sqlalchemy import Uuid, String, DateTime, ForeignKey
from datetime import datetime
from src.domain.enums import PriorityEnum, StatusEnum

class Base(DeclarativeBase):...

class UsersModel(Base):
    __tablename__ = 'users'

    user_id: Mapped[UUID] = mapped_column(Uuid, default=uuid4, primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    display_name: Mapped[str] = mapped_column(String(80))
    password_hash: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime, default= timenow)

class SessionsModel(Base):
    __tablename__ = 'sessions'

    session_id: Mapped[UUID] = mapped_column(Uuid, default=uuid4, primary_key=True)
    user_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey('users.id'))
    refresh_hash: Mapped[str] = mapped_column(String(64), unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=timenow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default= timenow)

class ProjectModel(Base):
    __tablename__ = 'projects'

    project_id: Mapped[UUID] = mapped_column(Uuid, default= uuid4, primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime, default=timenow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default= timenow)
    

class ProjectMembersModel(Base):
    __tablename__ = 'project_members'

    project_members_id: Mapped[UUID] = mapped_column(Uuid, default= uuid4, primary_key=True)
    project_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey('projects.project_id'))
    user_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey('users.user_id'))
    role: Mapped[str] = mapped_column(String(50))
    joined_at: Mapped[datetime] = mapped_column(DateTime, default=timenow)

class TasksModel(Base):
    __tablename__ = 'tasks'

    task_id: Mapped[UUID] = mapped_column(Uuid, default= uuid4, primary_key=True)
    project_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey('projects.project_id'))
    author_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey('users.user_id'))
    assignee_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey('users.user_id'))
    title: Mapped[str] = mapped_column(String(160))
    description: Mapped[str]
    status: Mapped[str] = mapped_column(String(16), default=StatusEnum.TODO)
    priority: Mapped[str] = mapped_column(String(8), default=PriorityEnum.MEDIUM)
    due_at: Mapped[datetime] = mapped_column(DateTime)
    completed_at: Mapped[datetime] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=timenow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default= timenow)

    comments = Mapped[list['CommentsModel']] = relationship(back_populates='task', cascade='all, delete')
    
class CommentsModel(Base):
    __tablename__ = 'comments'

    comment_id: Mapped[UUID] = mapped_column(Uuid, default=uuid4, primary_key=True)
    task_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey('tasks.task_id'), ondelete = 'CASCADE')
    author_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey('users.user_id'))
    body: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime, default=timenow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default= timenow)

    task = Mapped['TasksModel'] = relationship(back_populates='comments')