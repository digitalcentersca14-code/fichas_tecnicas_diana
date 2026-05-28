"""change mantenimiento_repuesto FK from equipos to repuestos_generales

Revision ID: 2b3c4d5e6f7g
Revises: 1a2b3c4d5e6f
Create Date: 2026-05-28 14:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel


# revision identifiers, used by Alembic.
revision: str = '2b3c4d5e6f7g'
down_revision: Union[str, None] = '1a2b3c4d5e6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_constraint(
        'mantenimientos_repuestos_repuesto_id_fkey',
        'mantenimientos_repuestos',
        type_='foreignkey',
    )
    op.drop_index(
        'ix_mantenimientos_repuestos_repuesto_id',
        table_name='mantenimientos_repuestos',
    )
    op.drop_column('mantenimientos_repuestos', 'repuesto_id')
    op.add_column(
        'mantenimientos_repuestos',
        sa.Column('repuesto_general_id', sa.Uuid(), nullable=False),
    )
    op.create_foreign_key(
        None,
        'mantenimientos_repuestos',
        'repuestos_generales',
        ['repuesto_general_id'],
        ['id'],
    )
    op.create_index(
        op.f('ix_mantenimientos_repuestos_repuesto_general_id'),
        'mantenimientos_repuestos',
        ['repuesto_general_id'],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f('ix_mantenimientos_repuestos_repuesto_general_id'),
        table_name='mantenimientos_repuestos',
    )
    op.drop_constraint(
        'mantenimientos_repuestos_repuesto_general_id_fkey',
        'mantenimientos_repuestos',
        type_='foreignkey',
    )
    op.drop_column('mantenimientos_repuestos', 'repuesto_general_id')
    op.add_column(
        'mantenimientos_repuestos',
        sa.Column('repuesto_id', sa.Uuid(), nullable=False),
    )
    op.create_foreign_key(
        None,
        'mantenimientos_repuestos',
        'equipos',
        ['repuesto_id'],
        ['id'],
    )
    op.create_index(
        op.f('ix_mantenimientos_repuestos_repuesto_id'),
        'mantenimientos_repuestos',
        ['repuesto_id'],
        unique=False,
    )
