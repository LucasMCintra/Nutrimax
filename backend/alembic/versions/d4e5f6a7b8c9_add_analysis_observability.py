"""add analysis observability metrics

Revision ID: d4e5f6a7b8c9
Revises: c3d4e5f6a7b8

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "d4e5f6a7b8c9"
down_revision: Union[str, None] = "c3d4e5f6a7b8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "meal_analyses",
        sa.Column("execution_time", sa.Numeric(precision=8, scale=2), nullable=True),
    )
    op.add_column(
        "meal_analyses", sa.Column("model_used", sa.String(length=100), nullable=True)
    )
    op.add_column(
        "meal_analyses", sa.Column("retry_count", sa.Integer(), nullable=True)
    )
    op.add_column(
        "meal_analyses", sa.Column("http_status", sa.Integer(), nullable=True)
    )
    op.add_column("meal_analyses", sa.Column("image_size", sa.Integer(), nullable=True))
    op.add_column(
        "meal_analyses",
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=True),
    )
    op.create_index(
        "ix_meal_analyses_user_id", "meal_analyses", ["user_id"], unique=False
    )


def downgrade() -> None:
    op.drop_index("ix_meal_analyses_user_id", table_name="meal_analyses")
    op.drop_column("meal_analyses", "user_id")
    op.drop_column("meal_analyses", "image_size")
    op.drop_column("meal_analyses", "http_status")
    op.drop_column("meal_analyses", "retry_count")
    op.drop_column("meal_analyses", "model_used")
    op.drop_column("meal_analyses", "execution_time")
