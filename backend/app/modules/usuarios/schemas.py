from pydantic import BaseModel, EmailStr


class UsuarioRead(BaseModel):
    id: int
    nombre: str
    apellido: str
    email: EmailStr
