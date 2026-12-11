import polars as pl


def offensive_plays(plays: pl.DataFrame, team: str) -> pl.DataFrame:
    return plays.filter(
        (pl.col("posteam") == team)
        & pl.col("play_type").is_in(["pass", "run"])
    )