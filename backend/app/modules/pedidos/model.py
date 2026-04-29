from datetime import datetime

from sqlmodel import Field, SQLModel


class EstadoPedido(SQLModel, table=True):
    __tablename__ = "estado_pedido"
    codigo: str = Field(primary_key=True, max_length=20)
    es_terminal: bool = Field(default=False)


class HistorialEstadoPedido(SQLModel, table=True):
    __tablename__ = "historial_estado_pedido"
    id: int | None = Field(default=None, primary_key=True)
    pedido_id: int = Field(foreign_key="pedido.id")
    estado_desde: str | None = Field(default=None, foreign_key="estadopedido.codigo")
    estado_hasta: str = Field(foreign_key="estadopedido.codigo")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Pedido(SQLModel, table=True):
    __tablename__ = "pedido"
    id: int | None = Field(default=None, primary_key=True)
    estado_codigo: str = Field(foreign_key="estadopedido.codigo")
    total: float
    costo_envio: float = Field(default=50.0)
    forma_pago_codigo: str = Field(foreign_key="formapago.codigo")
    direccion_id: int | None = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
