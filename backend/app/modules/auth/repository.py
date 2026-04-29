from app.core.repository import BaseRepository
from app.modules.auth.model import Role


class RoleRepository(BaseRepository[Role]):
    def __init__(self, session):
        super().__init__(session, Role)
