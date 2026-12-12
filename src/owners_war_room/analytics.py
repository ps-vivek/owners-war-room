import polars as pl

from owners_war_room.domain import (
    DistanceTendency,
    DownTendency,
    FieldPositionTendency,
    PlayEvidence,
)


def offensive_plays(plays: pl.DataFrame, team: str) -> pl.DataFrame:
    return plays.filter(
        (pl.col("posteam") == team) & pl.col("play_type").is_in(["pass", "run"])
    )


def down_tendency(plays: pl.DataFrame, team: str, down: int) -> DownTendency:
    selected = offensive_plays(plays, team).filter(pl.col("down") == down)

    if selected.is_empty():
        raise ValueError(f"No offensive plays found for {team} on down {down}")

    pass_plays = selected.filter(pl.col("play_type") == "pass").height

    by_distance = (
        selected.with_columns(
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
            (pl.col("play_type") == "pass").mean().alias("pass_rate"),
            pl.col("epa").mean().alias("mean_epa"),
            pl.col("ydstogo").min().alias("min_distance"),
        )
        .sort("min_distance")
    )

    by_field_position = (
        selected.with_columns(
            pl.when(pl.col("yardline_100") >= 80)
            .then(pl.lit("backed_up"))
            .when(pl.col("yardline_100") >= 50)
            .then(pl.lit("own_half"))
            .when(pl.col("yardline_100") > 20)
            .then(pl.lit("plus_territory"))
            .otherwise(pl.lit("red_zone"))
            .alias("zone")
        )
        .group_by("zone")
        .agg(
            pl.len().alias("plays"),
            (pl.col("play_type") == "pass").mean().alias("pass_rate"),
            pl.col("epa").mean().alias("mean_epa"),
            pl.col("yardline_100").max().alias("max_yardline"),
        )
        .sort("max_yardline", descending=True)
    )

    evidence = [
        PlayEvidence(
            game_id=row["game_id"],
            play_id=int(row["play_id"]),
        )
        for row in selected.select("game_id", "play_id")
        .sort(["game_id", "play_id"])
        .iter_rows(named=True)
    ]

    mean_epa = selected["epa"].mean()
    if not isinstance(mean_epa, float):
        raise TypeError("EPA mean must be a float")

    return DownTendency(
        team=team,
        down=down,
        plays=selected.height,
        pass_plays=pass_plays,
        pass_rate=pass_plays / selected.height,
        mean_epa=mean_epa,
        by_distance=[
            DistanceTendency(
                distance=row["distance"],
                plays=row["plays"],
                pass_rate=row["pass_rate"],
                mean_epa=row["mean_epa"],
            )
            for row in by_distance.iter_rows(named=True)
        ],
        by_field_position=[
            FieldPositionTendency(
                zone=row["zone"],
                plays=row["plays"],
                pass_rate=row["pass_rate"],
                mean_epa=row["mean_epa"],
            )
            for row in by_field_position.iter_rows(named=True)
        ],
        evidence=evidence,
    )
