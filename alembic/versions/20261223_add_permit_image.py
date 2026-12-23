"""Add permit image to guard permits."""

from alembic import op
import sqlalchemy as sa


revision = "20261223_permit_image"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "guard_permits",
        sa.Column("permit_image", sa.String(length=500), nullable=True),
    )


def downgrade() -> None:
    op.drop_column("guard_permits", "permit_image")
