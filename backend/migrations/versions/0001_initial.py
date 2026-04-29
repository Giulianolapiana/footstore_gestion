"""initial schema

Revision ID: 0001_initial
Revises: 
Create Date: 2026-04-28 00:00:00.000000

"""

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "role",
        sa.Column("codigo", sa.String(length=20), primary_key=True, nullable=False),
    )

    op.create_table(
        "usuario",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("nombre", sa.String(), nullable=False),
        sa.Column("apellido", sa.String(), nullable=False),
        sa.Column("email", sa.String(length=254), nullable=False),
        sa.Column("password_hash", sa.String(length=60), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(), nullable=True),
    )
    op.create_index("ix_usuario_email", "usuario", ["email"], unique=True)

    op.create_table(
        "usuario_rol",
        sa.Column("usuario_id", sa.Integer(), nullable=False),
        sa.Column("rol_codigo", sa.String(length=20), nullable=False),
        sa.ForeignKeyConstraint(["usuario_id"], ["usuario.id"]),
        sa.ForeignKeyConstraint(["rol_codigo"], ["role.codigo"]),
        sa.PrimaryKeyConstraint("usuario_id", "rol_codigo"),
    )

    op.create_table(
        "refresh_token",
        sa.Column("token_hash", sa.String(length=64), primary_key=True, nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("expires_at", sa.DateTime(), nullable=False),
        sa.Column("revoked_at", sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(["user_id"], ["usuario.id"]),
    )

    op.create_table(
        "estado_pedido",
        sa.Column("codigo", sa.String(length=20), primary_key=True, nullable=False),
        sa.Column("es_terminal", sa.Boolean(), nullable=False),
    )

    op.create_table(
        "forma_pago",
        sa.Column("codigo", sa.String(length=20), primary_key=True, nullable=False),
        sa.Column("habilitado", sa.Boolean(), nullable=False),
    )

    op.create_table(
        "pedido",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("estado_codigo", sa.String(length=20), nullable=False),
        sa.Column("total", sa.Float(), nullable=False),
        sa.Column("costo_envio", sa.Float(), nullable=False),
        sa.Column("forma_pago_codigo", sa.String(length=20), nullable=False),
        sa.Column("direccion_id", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(["estado_codigo"], ["estado_pedido.codigo"]),
        sa.ForeignKeyConstraint(["forma_pago_codigo"], ["forma_pago.codigo"]),
    )

    op.create_table(
        "historial_estado_pedido",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("pedido_id", sa.Integer(), nullable=False),
        sa.Column("estado_desde", sa.String(length=20), nullable=True),
        sa.Column("estado_hasta", sa.String(length=20), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(["pedido_id"], ["pedido.id"]),
        sa.ForeignKeyConstraint(["estado_desde"], ["estado_pedido.codigo"]),
        sa.ForeignKeyConstraint(["estado_hasta"], ["estado_pedido.codigo"]),
    )

    op.create_table(
        "pago",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("pedido_id", sa.Integer(), nullable=True),
        sa.Column("mp_payment_id", sa.Integer(), nullable=True),
        sa.Column("mp_status", sa.String(), nullable=False),
        sa.Column("external_reference", sa.String(), nullable=False),
        sa.Column("idempotency_key", sa.String(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("pago")
    op.drop_table("historial_estado_pedido")
    op.drop_table("pedido")
    op.drop_table("forma_pago")
    op.drop_table("estado_pedido")
    op.drop_table("refresh_token")
    op.drop_table("usuario_rol")
    op.drop_index("ix_usuario_email", table_name="usuario")
    op.drop_table("usuario")
    op.drop_table("role")
