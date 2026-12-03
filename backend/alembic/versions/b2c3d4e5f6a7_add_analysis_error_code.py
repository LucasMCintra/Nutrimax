"""add analysis error code

Revision ID: b2c3d4e5f6a7
Revises: 9d8e7f6a5b4c

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "b2c3d4e5f6a7"
down_revision: str | None = "9d8e7f6a5b4c"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "meal_analyses", sa.Column("error_code", sa.String(length=50), nullable=True)
    )


def downgrade() -> None:
    op.drop_column("meal_analyses", "error_code")
