from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional


class ContagionLevel(Enum):
    EPIDEMIC = "EPIDEMIC"
    SPREADING = "SPREADING"
    INFECTING = "INFECTING"
    DORMANT = "DORMANT"
    EXTINCT = "EXTINCT"


@dataclass
class TokenSnapshot:
    timestamp: datetime
    holder_count: int
    volume_24h: float
    transfer_count: int
    wallet_ages: list
    flip_ratio: float
    token_address: Optional[str] = None

    def __post_init__(self):
        if self.holder_count < 0:
            raise ValueError(f"holder_count cannot be negative: {self.holder_count}")
        if not 0.0 <= self.flip_ratio <= 1.0:
            raise ValueError(f"flip_ratio must be 0.0-1.0: {self.flip_ratio}")


@dataclass
class ContagionResult:
    outbreak_score: float
    classification: ContagionLevel
    metrics: dict
    summary: str
    token_address: Optional[str] = None
