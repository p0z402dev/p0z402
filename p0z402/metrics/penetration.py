import math
from p0z402.models import TokenSnapshot


class PenetrationAnalyzer:
    def calculate(self, snapshots: list) -> float:
        if len(snapshots) < 2:
            return 0.0
        sorted_snaps = sorted(snapshots, key=lambda s: s.timestamp)
        first, latest = sorted_snaps[0], sorted_snaps[-1]
        if first.holder_count == 0:
            return 0.0
        growth_ratio = (latest.holder_count - first.holder_count) / first.holder_count
        if growth_ratio <= 0:
            return 0.0
        days = max(1, (latest.timestamp - first.timestamp).days)
        acceleration = growth_ratio / math.log1p(days)
        score = min(100.0, acceleration * 50.0)
        return round(score, 2)
