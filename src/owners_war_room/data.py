import nflreadpy as nfl
import polars as pl


def load_plays(season: int) -> pl.DataFrame:
    return nfl.load_pbp(seasons=season)
