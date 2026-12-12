import polars as pl
import pytest

from owners_war_room.analytics import down_tendency, offensive_plays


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


def test_down_tendency_calculates_overall_and_distance_split() -> None:
    plays = pl.DataFrame(
        {
            "posteam": ["GB", "GB", "GB", "GB", "GB", "GB", "DET", "GB"],
            "play_type": [
                "run",
                "pass",
                "pass",
                "pass",
                "run",
                "pass",
                "pass",
                "kickoff",
            ],
            "down": [3, 3, 3, 3, 3, 2, 3, 3],
            "ydstogo": [2, 3, 5, 10, 12, 5, 5, 5],
            "yardline_100": [85, 80, 50, 21, 20, 50, 50, 50],
            "epa": [0.0, 1.0, 0.5, -0.5, 0.5, 9.0, 9.0, 9.0],
            "game_id": [
                "2025_02_GB_CHI",
                "2025_01_GB_DET",
                "2025_01_GB_DET",
                "2025_02_GB_CHI",
                "2025_01_GB_DET",
                "2025_03_GB_MIN",
                "2025_03_DET_GB",
                "2025_03_GB_MIN",
            ],
            "play_id": [20.0, 30.0, 10.0, 5.0, 40.0, 999.0, 999.0, 999.0],
        }
    )

    result = down_tendency(plays, "GB", 3)

    assert result.plays == 5
    assert result.pass_plays == 3
    assert result.pass_rate == pytest.approx(0.6)
    assert result.mean_epa == pytest.approx(0.3)
    assert [row.distance for row in result.by_distance] == [
        "short",
        "medium",
        "long",
    ]
    assert [row.plays for row in result.by_distance] == [2, 1, 2]
    assert [row.pass_rate for row in result.by_distance] == pytest.approx(
        [0.5, 1.0, 0.5]
    )
    assert [row.zone for row in result.by_field_position] == [
        "backed_up",
        "own_half",
        "plus_territory",
        "red_zone",
    ]
    assert [row.plays for row in result.by_field_position] == [2, 1, 1, 1]
    assert [row.pass_rate for row in result.by_field_position] == pytest.approx(
        [0.5, 1.0, 1.0, 0.0]
    )
    assert [row.mean_epa for row in result.by_field_position] == pytest.approx(
        [0.5, 0.5, -0.5, 0.5]
    )
    assert [(row.game_id, row.play_id) for row in result.evidence] == [
        ("2025_01_GB_DET", 10),
        ("2025_01_GB_DET", 30),
        ("2025_01_GB_DET", 40),
        ("2025_02_GB_CHI", 5),
        ("2025_02_GB_CHI", 20),
    ]
