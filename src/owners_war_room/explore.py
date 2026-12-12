import nflreadpy as nfl
import polars as pl
from owners_war_room.data import load_plays
from owners_war_room.analytics import offensive_plays

plays = load_plays(2025)

print("All plays:", plays.shape)
print("First columns:", plays.columns[:20])

packers = plays.filter(pl.col("posteam") == "GB")

print("Packers rows:", packers.height)
print(
    packers.select(
        "week",
        "down",
        "ydstogo",
        "yardline_100",
        "play_type",
        "epa",
        "desc",
    ).head(5)
)

print(
    packers.group_by("play_type")
    .len()
    .sort("len", descending=True)
)

offense = offensive_plays(plays,"GB")

print("Offensive plays:", offense.height)
print(offense.group_by("down").len().sort("down"))

print(
    offense.filter(pl.col("down").is_null()).select(
        "week",
        "play_type",
        "yardline_100",
        "epa",
        "desc",
    )
)

third_down = offense.filter(pl.col("down") == 3)
pass_plays = third_down.filter(pl.col("play_type") == "pass").height
pass_rate = pass_plays / third_down.height
mean_epa = third_down["epa"].mean()

print("Third-down plays:", third_down.height)
print("Pass plays:", pass_plays)
print(f"Pass rate: {pass_rate:.1%}")
print(f"Mean EPA: {mean_epa:.3f}")

third_by_distance = (
    third_down.with_columns(
        pl.when(pl.col("ydstogo") <= 3)
        .then(pl.lit("short"))
        .when(pl.col("ydstogo") <= 6)
        .then(pl.lit("medium"))
        .otherwise(pl.lit("long"))
        .alias("distance")
    )
    .group_by("distance")
    .agg(
        pl.len().alias("plays"),
        (pl.col("play_type") == "pass")
        .cast(pl.Float64)
        .mean()
        .alias("pass_rate"),
        pl.col("epa").mean().alias("mean_epa"),
        pl.col("ydstogo").min().alias("min_distance"),
    )
    .sort("min_distance")
)

print(third_by_distance)