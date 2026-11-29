from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "3c762c02b40a"
down_revision: Union[str, Sequence[str], None] = "f8b7a9b87ae2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.create_table(
        "imei_device",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("brand", sa.String(length=128), nullable=False),
        sa.Column("tac", sa.String(length=16), nullable=False),
        sa.Column("specs", sa.String(length=500), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("tac"),
    )


def downgrade() -> None:
    op.drop_table("imei_device")