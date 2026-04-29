from pydantic import BaseModel


class PagoRead(BaseModel):
    id: int
    mp_status: str
