import polars as pl

from owners_war_room.analytics import offensive_plays


def test_offensive_plays_keeps_only_team_pass_and_run() -> None:
    plays = pl.DataFrame(
        {
            "posteam": ["GB", "GB", "GB", "DET", "GB"],
            "play_type": ["pass", "run", "kickoff", "pass", "no_play"],
        }
    )

    result = offensive_plays(plays, "GB")

    assert result.height == 2
    assert result["play_type"].to_list() == ["pass", "run"]