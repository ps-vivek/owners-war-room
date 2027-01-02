import typer

from owners_war_room.analytics import down_tendency
from owners_war_room.data import load_plays
from owners_war_room.ingest import (
    ingest_depth_charts,
    ingest_games,
    ingest_injuries,
    ingest_plays,
    ingest_rosters,
)

app = typer.Typer(help="Owner's War Room scouting tools.")


@app.callback()
def main() -> None:
    """Owner's War Room scouting tools."""


@app.command()
def tendencies(
    team: str = "GB", season: int = 2025, down: int = 3, evidence: bool = False
) -> None:
    result = down_tendency(load_plays(season), team.upper(), down)

    typer.echo(f"{result.team} {season}, down {result.down}: {result.plays} plays")
    typer.echo(f"Pass: {result.pass_plays} ({result.pass_rate:.1%})")
    typer.echo(f"Mean EPA: {result.mean_epa:+.3f}")

    for row in result.by_distance:
        typer.echo(
            f"{row.distance}: {row.plays} plays, "
            f"{row.pass_rate:.1%} pass, {row.mean_epa:+.3f} EPA"
        )
        typer.echo("\nField position:")
    for field_row in result.by_field_position:
        typer.echo(
            f"{field_row.zone}: {field_row.plays} plays, "
            f"{field_row.pass_rate:.1%} pass, {field_row.mean_epa:+.3f} EPA"
        )

    if evidence:
        typer.echo(f"\nEvidence ({len(result.evidence)} plays):")
        for play in result.evidence:
            typer.echo(f"{play.game_id} play {play.play_id}")

@app.command()
def ingest(season: int = 2025) -> None:
    ingest_games(season)
    ingest_plays(season)
    ingest_injuries(season)
    ingest_rosters(season)
    ingest_depth_charts(season)
    typer.echo(f"Season {season} ingested.")

