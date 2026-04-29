from datetime import datetime

from sqlmodel import Field, SQLModel


class Role(SQLModel, table=True):
    __tablename__ = "role"
    codigo: str = Field(primary_key=True, max_length=20)


class RefreshToken(SQLModel, table=True):
    __tablename__ = "refresh_token"
    token_hash: str = Field(primary_key=True, max_length=64)
    user_id: int = Field(foreign_key="usuario.id")
    expires_at: datetime
    revoked_at: datetime | None = None
