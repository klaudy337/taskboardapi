from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import jwt
import bcrypt
from src.infrastructure.settings import settings
from datetime import datetime, timezone, timedelta
from src.infrastructure.models import UsersModel
from src.infrastructure.session import get_session
from src.domain.exceptions import NotFoundError, UnAuth

security = HTTPBearer()

def hash_password(password:str):
    bytes_pass = password.encode()
    hash_pwd = bcrypt.hashpw(bytes_pass, bcrypt.gensalt())
    return hash_pwd.decode()

def verify_password(password:str, hash_password:str):
    password = password.encode()
    hash_password = hash_password.encode()
    return bcrypt.checkpw(password, hash_password)

def create_access_token(subject: str):
    now = datetime.now(timezone(timedelta(hours=3)))
    exp = now + timedelta(hours=3)
    payload = {
        'iat': now.timestamp(),
        'exp': exp.timestamp(),
        'sub': str(subject)
    }
    return jwt.encode(payload, settings.secret_key, algorithm=settings.jwt_algorithm)

def decode_access_token(token:str):
    return jwt.decode(token, key= settings.secret_key, algorithms= settings.jwt_algorithm)

async def get_current_user(
        crendentials: HTTPAuthorizationCredentials = Depends(security),
        session: AsyncSession = Depends(get_session)):
    token = crendentials.credentials
    payload = create_access_token(token)
    if not payload or not 'sub' in payload:
        raise UnAuth(detail=f'Invalid Token or crendentials')

    user_id = payload.get('sub')
    stmt = select(UsersModel).where(UsersModel.user_id == user_id)
    result = (await session.execute(stmt)).scalar_one_or_none()
    if not result:
        raise NotFoundError(f'User Not Found')