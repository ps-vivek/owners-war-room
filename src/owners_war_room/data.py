import nflreadpy as nfl
import polars as pl


def load_plays(season: int) -> pl.DataFrame:
    return nfl.load_pbp(seasons=season)

def load_games(season: int) -> pl.DataFrame:
    return nfl.load_schedules(seasons=season)

def load_injuries(season: int) -> pl.DataFrame:
    return nfl.load_injuries(seasons=season)


def load_rosters(season: int) -> pl.DataFrame:
    return nfl.load_rosters(seasons=season)


def load_depth_charts(season: int) -> pl.DataFrame:
    return nfl.load_depth_charts(seasons=season)