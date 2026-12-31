"""create games and plays tables

Revision ID: 7b060d6cdea1
Revises: 
Create Date: 2026-12-30 22:16:59.794068

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7b060d6cdea1'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "games",
        sa.Column("game_id", sa.String(), nullable=False),
        sa.Column("season", sa.Integer(), nullable=False),
        sa.Column("week", sa.Integer(), nullable=False),
        sa.Column("home_team", sa.String(), nullable=False),
        sa.Column("away_team", sa.String(), nullable=False),
        sa.PrimaryKeyConstraint("game_id"),
    )
    op.create_table(
        "plays",
        sa.Column("game_id", sa.String(), nullable=False),
        sa.Column("play_id", sa.Integer(), nullable=False),
        sa.Column("posteam", sa.String(), nullable=True),
        sa.Column("defteam", sa.String(), nullable=True),
        sa.Column("qtr", sa.Integer(), nullable=True),
        sa.Column("down", sa.Integer(), nullable=True),
        sa.Column("ydstogo", sa.Integer(), nullable=True),
        sa.Column("yardline_100", sa.Float(), nullable=True),
        sa.Column("play_type", sa.String(), nullable=True),
        sa.Column("epa", sa.Float(), nullable=True),
        sa.Column("play_desc", sa.String(), nullable=True),
        sa.ForeignKeyConstraint(["game_id"], ["games.game_id"]),
        sa.PrimaryKeyConstraint("game_id", "play_id"),
    )

def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("plays")
    op.drop_table("games")
