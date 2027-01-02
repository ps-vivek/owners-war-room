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

injuries = sa.Table(
    "injuries",
    metadata,
    sa.Column("season", sa.Integer, primary_key=True),
    sa.Column("week", sa.Integer, primary_key=True),
    sa.Column("team", sa.String, primary_key=True),
    sa.Column("gsis_id", sa.String, primary_key=True),
    sa.Column("position", sa.String),
    sa.Column("full_name", sa.String),
    sa.Column("report_status", sa.String),
    sa.Column("report_primary_injury", sa.String),
    sa.Column("report_secondary_injury", sa.String),
    sa.Column("practice_status", sa.String),
    sa.Column("practice_primary_injury", sa.String),
    sa.Column("practice_secondary_injury", sa.String),
)

rosters = sa.Table(
    "rosters",
    metadata,
    sa.Column("season", sa.Integer, primary_key=True),
    sa.Column("team", sa.String, primary_key=True),
    sa.Column("gsis_id", sa.String, primary_key=True),
    sa.Column("full_name", sa.String),
    sa.Column("position", sa.String),
    sa.Column("depth_chart_position", sa.String),
    sa.Column("jersey_number", sa.Integer),
    sa.Column("status", sa.String),
    sa.Column("week", sa.Integer),
)

depth_charts = sa.Table(
    "depth_charts",
    metadata,
    sa.Column("dt", sa.DateTime(timezone=True), primary_key=True),
    sa.Column("team", sa.String, primary_key=True),
    sa.Column("gsis_id", sa.String, primary_key=True),
    sa.Column("pos_id", sa.Integer, primary_key=True),
    sa.Column("pos_slot", sa.Integer, primary_key=True),
    sa.Column("player_name", sa.String),
    sa.Column("pos_abb", sa.String),
    sa.Column("pos_name", sa.String),
    sa.Column("pos_rank", sa.Integer),
)