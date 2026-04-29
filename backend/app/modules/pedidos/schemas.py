from pydantic import BaseModel


class PedidoRead(BaseModel):
    id: int
    estado_codigo: str
    total: float
