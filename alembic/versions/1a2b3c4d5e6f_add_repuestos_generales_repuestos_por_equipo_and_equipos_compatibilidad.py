"""add repuestos_generales, repuestos_por_equipo and equipos_compatibilidad

Revision ID: 1a2b3c4d5e6f
Revises: e439c6b3b436
Create Date: 2026-05-28 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel


# revision identifiers, used by Alembic.
revision: str = '1a2b3c4d5e6f'
down_revision: Union[str, None] = 'e439c6b3b436'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # repuestos_generales
    op.create_table('repuestos_generales',
        sa.Column('id', sa.Uuid(), nullable=False),
        sa.Column('codigo_repuesto', sqlmodel.sql.sqltypes.AutoString(length=100), nullable=False),
        sa.Column('nombre', sqlmodel.sql.sqltypes.AutoString(length=200), nullable=False),
        sa.Column('descripcion', sqlmodel.sql.sqltypes.AutoString(length=500), nullable=True),
        sa.Column('marca', sqlmodel.sql.sqltypes.AutoString(length=100), nullable=True),
        sa.Column('modelo', sqlmodel.sql.sqltypes.AutoString(length=100), nullable=True),
        sa.Column('numero_serie', sqlmodel.sql.sqltypes.AutoString(length=100), nullable=True),
        sa.Column('cantidad_stock', sa.Float(), nullable=False),
        sa.Column('ubicacion_almacen', sqlmodel.sql.sqltypes.AutoString(length=300), nullable=True),
        sa.Column('observaciones', sqlmodel.sql.sqltypes.AutoString(length=500), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index(
        op.f('ix_repuestos_generales_codigo_repuesto'),
        'repuestos_generales',
        ['codigo_repuesto'],
        unique=True,
    )
    op.create_index(
        op.f('ix_repuestos_generales_nombre'),
        'repuestos_generales',
        ['nombre'],
        unique=False,
    )

    # repuestos_por_equipo
    op.create_table('repuestos_por_equipo',
        sa.Column('id', sa.Uuid(), nullable=False),
        sa.Column('repuesto_general_id', sa.Uuid(), nullable=False),
        sa.Column('equipo_id', sa.Uuid(), nullable=False),
        sa.Column('clasificacion', sqlmodel.sql.sqltypes.AutoString(length=200), nullable=True),
        sa.Column('observaciones', sqlmodel.sql.sqltypes.AutoString(length=500), nullable=True),
        sa.ForeignKeyConstraint(
            ['repuesto_general_id'],
            ['repuestos_generales.id'],
        ),
        sa.ForeignKeyConstraint(
            ['equipo_id'],
            ['equipos.id'],
        ),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index(
        op.f('ix_repuestos_por_equipo_repuesto_general_id'),
        'repuestos_por_equipo',
        ['repuesto_general_id'],
        unique=False,
    )
    op.create_index(
        op.f('ix_repuestos_por_equipo_equipo_id'),
        'repuestos_por_equipo',
        ['equipo_id'],
        unique=False,
    )

    # equipos_compatibilidad
    op.create_table('equipos_compatibilidad',
        sa.Column('id', sa.Uuid(), nullable=False),
        sa.Column('componente_id', sa.Uuid(), nullable=False),
        sa.Column('equipo_destino_id', sa.Uuid(), nullable=False),
        sa.Column('descripcion', sqlmodel.sql.sqltypes.AutoString(length=500), nullable=True),
        sa.ForeignKeyConstraint(
            ['componente_id'],
            ['equipos.id'],
        ),
        sa.ForeignKeyConstraint(
            ['equipo_destino_id'],
            ['equipos.id'],
        ),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index(
        op.f('ix_equipos_compatibilidad_componente_id'),
        'equipos_compatibilidad',
        ['componente_id'],
        unique=False,
    )
    op.create_index(
        op.f('ix_equipos_compatibilidad_equipo_destino_id'),
        'equipos_compatibilidad',
        ['equipo_destino_id'],
        unique=False,
    )


def downgrade() -> None:
    op.drop_table('equipos_compatibilidad')
    op.drop_table('repuestos_por_equipo')
    op.drop_table('repuestos_generales')
