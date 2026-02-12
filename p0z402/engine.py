from p0z402.models import TokenSnapshot, ContagionResult, ContagionLevel
from p0z402.metrics.spread_velocity import SpreadVelocityAnalyzer
from p0z402.metrics.penetration import PenetrationAnalyzer
from p0z402.metrics.depth import DepthAnalyzer
from p0z402.metrics.immunity import ImmunityAnalyzer


class ContagionEngine:
    def __init__(self):
        self._velocity = SpreadVelocityAnalyzer()
        self._penetration = PenetrationAnalyzer()
        self._depth = DepthAnalyzer()
        self._immunity = ImmunityAnalyzer()

    def analyze(self, snapshots: list) -> ContagionResult:
        if not snapshots:
            raise ValueError("At least one snapshot is required")
        sorted_snaps = sorted(snapshots, key=lambda s: s.timestamp)
        metrics = {
            "spread_velocity": self._velocity.calculate(sorted_snaps),
            "wallet_penetration": self._penetration.calculate(sorted_snaps),
            "contagion_depth": self._depth.calculate(sorted_snaps),
            "immunity_index": self._immunity.calculate(sorted_snaps),
        }
        outbreak_score = round(
            metrics["spread_velocity"] * 0.35
            + metrics["wallet_penetration"] * 0.25
            + metrics["contagion_depth"] * 0.20
            + metrics["immunity_index"] * 0.20,
            2,
        )
        classification = self._classify(outbreak_score)
        summary = self._summarize(outbreak_score, classification, metrics)
        return ContagionResult(
            outbreak_score=outbreak_score,
            classification=classification,
            metrics=metrics,
            summary=summary,
        )

    def _classify(self, score: float) -> ContagionLevel:
        if score >= 90.0:
            return ContagionLevel.EPIDEMIC
        if score >= 70.0:
            return ContagionLevel.SPREADING
        if score >= 50.0:
            return ContagionLevel.INFECTING
        if score >= 25.0:
            return ContagionLevel.DORMANT
        return ContagionLevel.EXTINCT

    def _summarize(self, score: float, level: ContagionLevel, metrics: dict) -> str:
        top_metric = max(metrics, key=metrics.get)
        labels = {
            ContagionLevel.EPIDEMIC: "Viral explosion detected. Exponential wallet spread in progress.",
            ContagionLevel.SPREADING: "Healthy organic adoption. Token gaining new wallets consistently.",
            ContagionLevel.INFECTING: "Early traction signal. Growth is present but not yet accelerating.",
            ContagionLevel.DORMANT: "Stalled spread. Low new wallet activity — watch for catalyst.",
            ContagionLevel.EXTINCT: "No spread signal. Meme lifecycle appears over.",
        }
        return (
            f"{labels[level]} Strongest signal: {top_metric} "
            f"({metrics[top_metric]:.1f}/100). Outbreak score: {score:.1f}."
        )
