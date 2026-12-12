from pydantic import BaseModel


class DistanceTendency(BaseModel):
    distance: str
    plays: int
    pass_rate: float
    mean_epa: float


class FieldPositionTendency(BaseModel):
    zone: str
    plays: int
    pass_rate: float
    mean_epa: float


class PlayEvidence(BaseModel):
    game_id: str
    play_id: int


class DownTendency(BaseModel):
    team: str
    down: int
    plays: int
    pass_plays: int
    pass_rate: float
    mean_epa: float
    by_distance: list[DistanceTendency]
    by_field_position: list[FieldPositionTendency]
    evidence: list[PlayEvidence]
