"""add trgm

Revision ID: 20cb34639b23
Revises: 225ab091eafe
Create Date: 2025-06-02 15:44:50.606014

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '20cb34639b23'
down_revision: Union[str, None] = '225ab091eafe'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute('CREATE EXTENSION IF NOT EXISTS pg_trgm')
    op.create_index(
        'idx_activity_name_trgm',
        'activity',
        ['name'],
        postgresql_using='gin',
        postgresql_ops={'name': 'gin_trgm_ops'}
    )


def downgrade() -> None:
    op.drop_index('idx_activity_name_trgm', table_name='activity')
    op.execute('DROP EXTENSION IF EXISTS pg_trgm')
