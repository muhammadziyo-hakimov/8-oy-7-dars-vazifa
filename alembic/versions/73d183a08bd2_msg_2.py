"""msg 2

Revision ID: 73d183a08bd2
Revises: f17dbe2cd73c
Create Date: 2026-01-21 21:32:02.156537

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '73d183a08bd2'
down_revision: Union[str, Sequence[str], None] = 'f17dbe2cd73c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
