from app.core.uow import UnitOfWork


class PagoService:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow
