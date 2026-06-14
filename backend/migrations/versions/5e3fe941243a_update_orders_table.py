"""update orders table

Revision ID: 8f3a2f9a12cd
Revises: previous_revision_id
Create Date: 2026-05-29

"""

from alembic import op
import sqlalchemy as sa


revision = "8f3a2f9a12cd"
down_revision = "add_specs_images"
branch_labels = None
depends_on = None


def upgrade():

    op.add_column(
        "orders",
        sa.Column(
            "name",
            sa.String(length=255),
            nullable=False,
            server_default=""
        )
    )

    op.add_column(
        "orders",
        sa.Column(
            "phone",
            sa.String(length=100),
            nullable=False,
            server_default=""
        )
    )

    op.add_column(
        "orders",
        sa.Column(
            "email",
            sa.String(length=255),
            nullable=False,
            server_default=""
        )
    )

    op.add_column(
        "orders",
        sa.Column(
            "address",
            sa.Text(),
            nullable=False,
            server_default=""
        )
    )

    op.add_column(
        "orders",
        sa.Column(
            "comment",
            sa.Text(),
            nullable=True
        )
    )

    op.add_column(
        "orders",
        sa.Column(
            "total_price",
            sa.Numeric(
                precision=10,
                scale=2
            ),
            nullable=False,
            server_default="0"
        )
    )


def downgrade():

    op.drop_column(
        "orders",
        "total_price"
    )

    op.drop_column(
        "orders",
        "comment"
    )

    op.drop_column(
        "orders",
        "address"
    )

    op.drop_column(
        "orders",
        "email"
    )

    op.drop_column(
        "orders",
        "phone"
    )

    op.drop_column(
        "orders",
        "name"
    )
