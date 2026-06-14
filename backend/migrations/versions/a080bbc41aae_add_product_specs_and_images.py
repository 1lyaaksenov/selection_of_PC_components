from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers
revision = 'add_specs_images'
down_revision = '338eea5734aa'
branch_labels = None
depends_on = None


def upgrade():

    # =========================
    # PRODUCTS
    # =========================

    # характеристики товара
    op.add_column(
        'products',
        sa.Column(
            'specifications',
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=True,
            server_default='{}'
        )
    )

    # описание
    op.add_column(
        'products',
        sa.Column(
            'description',
            sa.Text(),
            nullable=True
        )
    )

    # фото товара
    op.add_column(
        'products',
        sa.Column(
            'images',
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=True,
            server_default='[]'
        )
    )

    # удаляем старую таблицу
    op.drop_table('product_specs')


def downgrade():

    op.create_table(
        'product_specs',
        sa.Column('id', sa.Integer(), primary_key=True),

        sa.Column(
            'product_id',
            sa.Integer(),
            sa.ForeignKey(
                'products.id',
                ondelete='CASCADE'
            )
        ),

        sa.Column(
            'key',
            sa.String(100),
            nullable=False
        ),

        sa.Column(
            'value',
            sa.String(255),
            nullable=False
        )
    )

    op.drop_column('products', 'images')
    op.drop_column('products', 'description')
    op.drop_column('products', 'specifications')