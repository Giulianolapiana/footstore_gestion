from sqlmodel import Session, select

from app.core.security import hash_password
from app.db.session import engine
from app.modules.auth.model import Role
from app.modules.pagos.model import FormaPago
from app.modules.pedidos.model import EstadoPedido
from app.modules.usuarios.model import Usuario, UsuarioRol


def seed_data() -> None:
    with Session(engine) as session:
        if not session.exec(select(Role)).first():
            session.add_all(
                [
                    Role(codigo="ADMIN"),
                    Role(codigo="STOCK"),
                    Role(codigo="PEDIDOS"),
                    Role(codigo="CLIENT"),
                ]
            )

        if not session.exec(select(EstadoPedido)).first():
            session.add_all(
                [
                    EstadoPedido(codigo="PENDIENTE", es_terminal=False),
                    EstadoPedido(codigo="CONFIRMADO", es_terminal=False),
                    EstadoPedido(codigo="EN_PREP", es_terminal=False),
                    EstadoPedido(codigo="EN_CAMINO", es_terminal=False),
                    EstadoPedido(codigo="ENTREGADO", es_terminal=True),
                    EstadoPedido(codigo="CANCELADO", es_terminal=True),
                ]
            )

        if not session.exec(select(FormaPago)).first():
            session.add_all(
                [
                    FormaPago(codigo="MERCADOPAGO", habilitado=True),
                    FormaPago(codigo="EFECTIVO", habilitado=True),
                    FormaPago(codigo="TRANSFERENCIA", habilitado=True),
                ]
            )

        admin = session.exec(
            select(Usuario).where(Usuario.email == "admin@foodstore.com")
        ).first()
        if not admin:
            admin = Usuario(
                nombre="Admin",
                apellido="FoodStore",
                email="admin@foodstore.com",
                password_hash=hash_password("Admin1234!"),
            )
            session.add(admin)
            session.flush()
            session.add(UsuarioRol(usuario_id=admin.id, rol_codigo="ADMIN"))

        session.commit()


if __name__ == "__main__":
    seed_data()
