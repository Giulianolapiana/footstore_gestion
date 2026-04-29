from sqlmodel import Field, SQLModel


class FormaPago(SQLModel, table=True):
    __tablename__ = "forma_pago"
    codigo: str = Field(primary_key=True, max_length=20)
    habilitado: bool = Field(default=True)


class Pago(SQLModel, table=True):
    __tablename__ = "pago"
    id: int | None = Field(default=None, primary_key=True)
    pedido_id: int | None = Field(default=None)
    mp_payment_id: int | None = Field(default=None)
    mp_status: str
    external_reference: str
    idempotency_key: str
