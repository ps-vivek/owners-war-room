"""create injuries rosters and depth charts tables

Revision ID: ae663f1c144f
Revises: 7b060d6cdea1
Create Date: 2027-01-01 22:59:48.932247

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ae663f1c144f'
down_revision: Union[str, Sequence[str], None] = '7b060d6cdea1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_table(
        "injuries",
        sa.Column("season", sa.Integer(), nullable=False),
        sa.Column("week", sa.Integer(), nullable=False),
        sa.Column("team", sa.String(), nullable=False),
        sa.Column("gsis_id", sa.String(), nullable=False),
        sa.Column("position", sa.String(), nullable=True),
        sa.Column("full_name", sa.String(), nullable=True),
        sa.Column("report_status", sa.String(), nullable=True),
        sa.Column("report_primary_injury", sa.String(), nullable=True),
        sa.Column("report_secondary_injury", sa.String(), nullable=True),
        sa.Column("practice_status", sa.String(), nullable=True),
        sa.Column("practice_primary_injury", sa.String(), nullable=True),
        sa.Column("practice_secondary_injury", sa.String(), nullable=True),
        sa.PrimaryKeyConstraint("season", "week", "team", "gsis_id"),
    )
    op.create_table(
        "rosters",
        sa.Column("season", sa.Integer(), nullable=False),
        sa.Column("team", sa.String(), nullable=False),
        sa.Column("gsis_id", sa.String(), nullable=False),
        sa.Column("full_name", sa.String(), nullable=True),
        sa.Column("position", sa.String(), nullable=True),
        sa.Column("depth_chart_position", sa.String(), nullable=True),
        sa.Column("jersey_number", sa.Integer(), nullable=True),
        sa.Column("status", sa.String(), nullable=True),
        sa.Column("week", sa.Integer(), nullable=True),
        sa.PrimaryKeyConstraint("season", "team", "gsis_id"),
    )
    op.create_table(
        "depth_charts",
        sa.Column("dt", sa.DateTime(timezone=True), nullable=False),
        sa.Column("team", sa.String(), nullable=False),
        sa.Column("gsis_id", sa.String(), nullable=False),
        sa.Column("pos_id", sa.Integer(), nullable=False),
        sa.Column("pos_slot", sa.Integer(), nullable=False),
        sa.Column("player_name", sa.String(), nullable=True),
        sa.Column("pos_abb", sa.String(), nullable=True),
        sa.Column("pos_name", sa.String(), nullable=True),
        sa.Column("pos_rank", sa.Integer(), nullable=True),
        sa.PrimaryKeyConstraint("dt", "team", "gsis_id", "pos_id", "pos_slot"),
    )


def downgrade() -> None:
    op.drop_table("depth_charts")
    op.drop_table("rosters")
    op.drop_table("injuries")
