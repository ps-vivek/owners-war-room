import polars as pl
from sqlalchemy.dialects.postgresql import insert as pg_insert

from owners_war_room.data import load_games, load_plays
from owners_war_room.db import engine, games, plays


def ingest_games(season: int) -> int:
    schedule = load_games(season)
    rows = (
        schedule.filter(pl.col("game_type").is_in(["REG", "WC", "DIV", "CON", "SB"]))
        .select("game_id", "season", "week", "home_team", "away_team")
        .unique(subset=["game_id"])
        .to_dicts()
    )
    stmt = pg_insert(games).values(rows).on_conflict_do_nothing(index_elements=["game_id"])
    with engine.begin() as conn:
        result = conn.execute(stmt)
    return result.rowcount

def ingest_plays(season: int) -> None:
    raw = load_plays(season)
    rows = (
        raw.select(
            "game_id",
            pl.col("play_id").cast(pl.Int64),
            "posteam",
            "defteam",
            "qtr",
            "down",
            "ydstogo",
            "yardline_100",
            "play_type",
            "epa",
            pl.col("desc").alias("play_desc"),
        )
        .unique(subset=["game_id", "play_id"])
        .to_dicts()
    )
    stmt = pg_insert(plays).on_conflict_do_nothing(index_elements=["game_id", "play_id"])
    with engine.begin() as conn:
        conn.execute(stmt, rows)