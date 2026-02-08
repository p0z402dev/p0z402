from p0z402.models import TokenSnapshot


class ImmunityAnalyzer:
    def calculate(self, snapshots: list) -> float:
        if not snapshots:
            return 50.0
        avg_flip = sum(s.flip_ratio for s in snapshots) / len(snapshots)
        immunity = (1.0 - avg_flip) * 100.0
        return round(max(0.0, min(100.0, immunity)), 2)
