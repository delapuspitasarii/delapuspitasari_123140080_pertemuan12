"""tambah kolom deskripsi

Revision ID: e2aadda65552
Revises: 8281c090a038
Create Date: 2026-12-06 16:49:32.618721

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e2aadda65552'
down_revision: Union[str, Sequence[str], None] = '8281c090a038'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("matkul", sa.Column("deskripsi", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("matkul", "deskripsi")