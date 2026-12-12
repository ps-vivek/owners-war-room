# Owner's War Room

An unofficial football opponent-scouting project built to learn production AI application engineering. The current version is a deterministic Python CLI: it calculates down tendencies from play-by-play data and can show the exact plays behind each result.

This project is not affiliated with the Green Bay Packers or the NFL. It does not provide betting advice or score predictions.

## Setup

Install [uv](https://docs.astral.sh/uv/), then from the repository root run:

```powershell
uv sync
```

uv creates the virtual environment and installs the locked dependencies.

## Run

```powershell
uv run owners-war-room tendencies --team GB --season 2025 --down 3
```

Example output:

```text
GB 2025, down 3: 221 plays
Pass: 154 (69.7%)
Mean EPA: +0.193
short: 88 plays, 42.0% pass, +0.095 EPA
medium: 37 plays, 89.2% pass, +0.055 EPA
long: 96 plays, 87.5% pass, +0.336 EPA

Field position:
backed_up: 21 plays, 90.5% pass, +0.804 EPA
own_half: 78 plays, 73.1% pass, -0.023 EPA
plus_territory: 82 plays, 65.9% pass, +0.263 EPA
red_zone: 40 plays, 60.0% pass, +0.150 EPA
```

Add `--evidence` to print the `game_id` and `play_id` for every play used:

```powershell
uv run owners-war-room tendencies --team GB --season 2025 --down 3 --evidence
```

## Definitions

- Data comes from `nflreadpy` play-by-play data for the requested season, including postseason plays when present in the source.
- Offensive plays are only `pass` and `run`. Kickoffs, punts, penalties, kneels, spikes, and other play types are excluded.
- Distance: `short` is 3 yards or less, `medium` is 4-6 yards, and `long` is 7 or more yards.
- Field position uses `yardline_100`, the distance from the opponent's end zone:
  - `backed_up`: 80 or more
  - `own_half`: 50-79
  - `plus_territory`: 21-49
  - `red_zone`: 20 or less
- EPA is supplied by the data source for each play. This project averages those supplied values; it does not build an EPA model.
- Evidence uses the composite key `(game_id, play_id)`. Together they identify one source play.

## Architecture

- `data.py` loads play-by-play data.
- `analytics.py` contains deterministic calculations.
- `domain.py` defines typed Pydantic results.
- `cli.py` is the Typer command-line controller.

## Quality checks

```powershell
uv run ruff format .
uv run ruff check .
uv run mypy src tests
uv run pytest
```

## Current limitations

The CLI does not yet adjust for opponent, score, time remaining, injuries, or personnel. Small samples can move mean EPA sharply. Evidence identifies the overall selected sample; it does not yet label each play by distance or field-position bucket in the DTO.
