from app.core.uow import UnitOfWork


class UsuarioService:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow
