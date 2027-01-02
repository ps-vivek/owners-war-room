import polars as pl
from sqlalchemy.dialects.postgresql import insert as pg_insert

from owners_war_room.data import (
    load_depth_charts,
    load_games,
    load_injuries,
    load_plays,
    load_rosters,
)
from owners_war_room.db import depth_charts, engine, games, injuries, plays, rosters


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

def ingest_injuries(season: int) -> None:
    frame = load_injuries(season)
    if frame.is_empty():
        raise ValueError(f"No injuries data returned for season {season}")
    rows = (
        frame.select(
            "season",
            "week",
            "team",
            "gsis_id",
            "position",
            "full_name",
            "report_status",
            "report_primary_injury",
            "report_secondary_injury",
            "practice_status",
            "practice_primary_injury",
            "practice_secondary_injury",
        )
        .unique(subset=["season", "week", "team", "gsis_id"])
        .to_dicts()
    )
    stmt = pg_insert(injuries).on_conflict_do_nothing(
        index_elements=["season", "week", "team", "gsis_id"]
    )
    with engine.begin() as conn:
        conn.execute(stmt, rows)


def ingest_rosters(season: int) -> None:
    frame = load_rosters(season)
    if frame.is_empty():
        raise ValueError(f"No rosters data returned for season {season}")
    dropped = frame.filter(pl.col("gsis_id").is_null()).height
    if dropped:
        print(f"rosters: dropping {dropped} rows with no gsis_id")
    rows = (
        frame.filter(pl.col("gsis_id").is_not_null())
        .with_columns(pl.col("jersey_number").cast(pl.Int64, strict=False))
        .select(
            "season",
            "team",
            "gsis_id",
            "full_name",
            "position",
            "depth_chart_position",
            "jersey_number",
            "status",
            "week",
        )
        .unique(subset=["season", "team", "gsis_id"])
        .to_dicts()
    )
    stmt = pg_insert(rosters).on_conflict_do_nothing(
        index_elements=["season", "team", "gsis_id"]
    )
    with engine.begin() as conn:
        conn.execute(stmt, rows)

def ingest_depth_charts(season: int) -> None:
    frame = load_depth_charts(season)
    if frame.is_empty():
        raise ValueError(f"No depth charts data returned for season {season}")
    dropped = frame.filter(pl.col("gsis_id").is_null()).height
    if dropped:
        print(f"depth_charts: dropping {dropped} rows with no gsis_id")
    rows = (
        frame.filter(pl.col("gsis_id").is_not_null())
        .with_columns(
            pl.col("dt").str.to_datetime(format="%Y-%m-%dT%H:%M:%SZ", time_zone="UTC"),
            pl.col("pos_id").cast(pl.Int64),
            pl.col("pos_slot").cast(pl.Int64),
            pl.col("pos_rank").cast(pl.Int64),
        )
        .select(
            "dt",
            "team",
            "gsis_id",
            "pos_id",
            "pos_slot",
            "player_name",
            "pos_abb",
            "pos_name",
            "pos_rank",
        )
        .unique(subset=["dt", "team", "gsis_id", "pos_id", "pos_slot"])
        .to_dicts()
    )
    stmt = pg_insert(depth_charts).on_conflict_do_nothing(
        index_elements=["dt", "team", "gsis_id", "pos_id", "pos_slot"]
    )
    with engine.begin() as conn:
        conn.execute(stmt, rows)