from datetime import datetime

from sqlmodel import Field, SQLModel


class Usuario(SQLModel, table=True):
    __tablename__ = "usuario"
    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    apellido: str
    email: str = Field(unique=True, index=True, max_length=254)
    password_hash: str = Field(max_length=60)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    deleted_at: datetime | None = None


class UsuarioRol(SQLModel, table=True):
    __tablename__ = "usuario_rol"
    usuario_id: int = Field(foreign_key="usuario.id", primary_key=True)
    rol_codigo: str = Field(foreign_key="role.codigo", primary_key=True)
