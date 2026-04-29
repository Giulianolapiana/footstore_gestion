from app.core.uow import UnitOfWork


class PedidoService:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow
