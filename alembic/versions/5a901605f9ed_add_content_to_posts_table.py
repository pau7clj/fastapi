"""add content to posts table

Revision ID: 5a901605f9ed
Revises: 72be4f414fc6
Create Date: 2026-02-11 21:30:36.286927

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5a901605f9ed'
down_revision: Union[str, Sequence[str], None] = '72be4f414fc6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
