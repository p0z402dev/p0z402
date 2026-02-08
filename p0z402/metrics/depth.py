import statistics
from p0z402.models import TokenSnapshot


class DepthAnalyzer:
    def calculate(self, snapshots: list) -> float:
        all_ages = []
        for snap in snapshots:
            all_ages.extend(snap.wallet_ages)
        if not all_ages:
            return 50.0
        if len(all_ages) == 1:
            return min(100.0, all_ages[0] / 7.30)
        mean_age = statistics.mean(all_ages)
        try:
            stdev = statistics.stdev(all_ages)
        except statistics.StatisticsError:
            stdev = 0.0
        age_score = min(100.0, mean_age / 3.65)
        diversity_bonus = min(20.0, stdev / 10.0)
        return round(min(100.0, age_score + diversity_bonus), 2)
