import typer

from owners_war_room.analytics import down_tendency
from owners_war_room.data import load_plays

app = typer.Typer(help="Owner's War Room scouting tools.")

@app.callback()
def main() -> None:
    """Owner's War Room scouting tools."""

@app.command()
def tendencies(team: str = "GB", season: int = 2025, down: int = 3) -> None:
    result = down_tendency(load_plays(season), team.upper(), down)

    typer.echo(f"{result.team} {season}, down {result.down}: {result.plays} plays")
    typer.echo(f"Pass: {result.pass_plays} ({result.pass_rate:.1%})")
    typer.echo(f"Mean EPA: {result.mean_epa:+.3f}")

    for row in result.by_distance:
        typer.echo(
            f"{row.distance}: {row.plays} plays, "
            f"{row.pass_rate:.1%} pass, {row.mean_epa:+.3f} EPA"
        )