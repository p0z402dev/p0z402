from p0z402.models import TokenSnapshot


class SpreadVelocityAnalyzer:
    def calculate(self, snapshots: list) -> float:
        if len(snapshots) < 2:
            return 0.0
        sorted_snaps = sorted(snapshots, key=lambda s: s.timestamp)
        first, latest = sorted_snaps[0], sorted_snaps[-1]
        days_elapsed = max(1, (latest.timestamp - first.timestamp).days)
        holder_growth = latest.holder_count - first.holder_count
        if holder_growth <= 0:
            return 0.0
        daily_rate = holder_growth / days_elapsed
        score = min(100.0, (daily_rate / 1000.0) * 100.0)
        return round(score, 2)
