"""add ml tables

Revision ID: 338eea5734aa
Revises: 5006439541d7
Create Date: 2026-05-12 16:34:34.706597

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '338eea5734aa'
down_revision: Union[str, Sequence[str], None] = '5006439541d7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        'ml_components',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('type', sa.String(50), nullable=False),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('score', sa.Float()),
        sa.Column('raw_json', sa.JSON())
    )

    op.create_table(
        'ml_builds',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('price', sa.Integer()),
        sa.Column('cpu_score', sa.Float()),
        sa.Column('gpu_score', sa.Float()),
        sa.Column('total_score', sa.Float()),
        sa.Column('raw_json', sa.JSON())
    )


def downgrade():
    op.drop_table('ml_builds')
    op.drop_table('ml_components')