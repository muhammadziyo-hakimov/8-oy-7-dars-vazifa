"""msg

Revision ID: f17dbe2cd73c
Revises: 5bf7ec755221
Create Date: 2026-01-21 21:29:46.065605

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f17dbe2cd73c'
down_revision: Union[str, Sequence[str], None] = '5bf7ec755221'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
