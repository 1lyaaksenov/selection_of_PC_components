"""initial schema

Revision ID: 5006439541d7
Revises: 
Create Date: 2026-05-04 12:31:00.478305

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5006439541d7'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # =====================
    # ROLES
    # =====================
    op.create_table(
        'roles',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=50), nullable=False)
    )

    # =====================
    # USERS
    # =====================
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('first_name', sa.String(100), nullable=False),
        sa.Column('last_name', sa.String(100), nullable=False),
        sa.Column('middle_name', sa.String(100)),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('password_hash', sa.Text(), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
        sa.Column('birth_date', sa.Date()),
        sa.Column('role_id', sa.Integer(), sa.ForeignKey('roles.id'))
    )

    # =====================
    # CATEGORIES
    # =====================
    op.create_table(
        'categories',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(100), nullable=False)
    )

    # =====================
    # SUPPLIERS
    # =====================
    op.create_table(
            'suppliers',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(255), nullable=False)
    )

    # =====================
    # WAREHOUSES
    # =====================
    op.create_table(
        'warehouses',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(255), nullable=False)
    )

    # =====================
    # PRODUCTS
    # =====================
    op.create_table(
        'products',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('price', sa.Numeric(10, 2), nullable=False),
        sa.Column('category_id', sa.Integer(), sa.ForeignKey('categories.id')),
        sa.Column('supplier_id', sa.Integer(), sa.ForeignKey('suppliers.id')),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now())
    )

    # =====================
    # PRODUCT SPECS
    # =====================
    op.create_table(
        'product_specs',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('product_id', sa.Integer(), sa.ForeignKey('products.id', ondelete='CASCADE')),
        sa.Column('key', sa.String(100), nullable=False),
        sa.Column('value', sa.String(255), nullable=False)
    )

    # =====================
    # WAREHOUSE STOCK
    # =====================
    op.create_table(
        'warehouse_stock',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('product_id', sa.Integer(), sa.ForeignKey('products.id', ondelete='CASCADE')),
        sa.Column('warehouse_id', sa.Integer(), sa.ForeignKey('warehouses.id', ondelete='CASCADE')),
        sa.Column('quantity', sa.Integer(), nullable=False, server_default="0")
    )

    # =====================
    # CARTS
    # =====================
    op.create_table(
        'carts',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.Integer(), sa.ForeignKey('users.id', ondelete='CASCADE'))
    )

    # =====================
    # CART ITEMS
    # =====================
    op.create_table(
        'cart_items',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('cart_id', sa.Integer(), sa.ForeignKey('carts.id', ondelete='CASCADE')),
        sa.Column('product_id', sa.Integer(), sa.ForeignKey('products.id')),
        sa.Column('quantity', sa.Integer(), nullable=False, server_default="1")
    )

    # =====================
    # ORDERS
    # =====================
    op.create_table(
        'orders',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.Integer(), sa.ForeignKey('users.id')),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
        sa.Column('status', sa.String(50), server_default='pending')
    )

    # =====================
    # ORDER ITEMS
    # =====================
    op.create_table(
        'order_items',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('order_id', sa.Integer(), sa.ForeignKey('orders.id', ondelete='CASCADE')),
        sa.Column('product_id', sa.Integer(), sa.ForeignKey('products.id')),
        sa.Column('price_at_purchase', sa.Numeric(10, 2), nullable=False),
        sa.Column('quantity', sa.Integer(), nullable=False)
    )

    # =====================
    # BUILDS
    # =====================
    op.create_table(
        'builds',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.Integer(), sa.ForeignKey('users.id', ondelete='CASCADE')),
        sa.Column('name', sa.String(255)),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now())
    )

    # =====================
    # BUILD ITEMS
    # =====================
    op.create_table(
        'build_items',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('build_id', sa.Integer(), sa.ForeignKey('builds.id', ondelete='CASCADE')),
        sa.Column('product_id', sa.Integer(), sa.ForeignKey('products.id'))
    )


def downgrade():
    op.drop_table('build_items')
    op.drop_table('builds')
    op.drop_table('order_items')
    op.drop_table('orders')
    op.drop_table('cart_items')
    op.drop_table('carts')
    op.drop_table('warehouse_stock')
    op.drop_table('product_specs')
    op.drop_table('products')
    op.drop_table('warehouses')
    op.drop_table('suppliers')
    op.drop_table('categories')
    op.drop_table('users')
    op.drop_table('roles')