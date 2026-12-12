from pydantic import BaseModel


class DistanceTendency(BaseModel):
    distance: str
    plays: int
    pass_rate: float
    mean_epa: float


class DownTendency(BaseModel):
    team: str
    down: int
    plays: int
    pass_plays: int
    pass_rate: float
    mean_epa: float
    by_distance: list[DistanceTendency]