import sqlalchemy as sa

DATABASE_URL = "postgresql+psycopg://owners:owners_dev_password@localhost:5432/owners_war_room"

engine = sa.create_engine(DATABASE_URL)

metadata = sa.MetaData()

games = sa.Table(
    "games",
    metadata,
    sa.Column("game_id", sa.String(), primary_key=True),
    sa.Column("season", sa.Integer(), nullable=False),
    sa.Column("week", sa.Integer(), nullable=False),
    sa.Column("home_team", sa.String(), nullable=False),
    sa.Column("away_team", sa.String(), nullable=False),
)

plays = sa.Table(
    "plays",
    metadata,
    sa.Column("game_id", sa.String(), sa.ForeignKey("games.game_id"), primary_key=True),
    sa.Column("play_id", sa.Integer(), primary_key=True),
    sa.Column("posteam", sa.String()),
    sa.Column("defteam", sa.String()),
    sa.Column("qtr", sa.Integer()),
    sa.Column("down", sa.Integer()),
    sa.Column("ydstogo", sa.Integer()),
    sa.Column("yardline_100", sa.Float()),
    sa.Column("play_type", sa.String()),
    sa.Column("epa", sa.Float()),
    sa.Column("play_desc", sa.String()),
)