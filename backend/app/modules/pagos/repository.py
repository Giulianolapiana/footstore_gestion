from app.core.repository import BaseRepository
from app.modules.pagos.model import FormaPago


class FormaPagoRepository(BaseRepository[FormaPago]):
    def __init__(self, session):
        super().__init__(session, FormaPago)
