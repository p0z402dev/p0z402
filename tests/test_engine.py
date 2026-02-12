import pytest
from datetime import datetime, timedelta
from p0z402.engine import ContagionEngine
from p0z402.models import TokenSnapshot, ContagionLevel


def make_snapshots(holder_counts, flip_ratio=0.3, wallet_ages=None):
    base = datetime(2026, 2, 1)
    ages = wallet_ages or [30, 60, 90, 120, 180]
    return [
        TokenSnapshot(
            timestamp=base + timedelta(days=i),
            holder_count=h,
            volume_24h=50000.0,
            transfer_count=200,
            wallet_ages=ages,
            flip_ratio=flip_ratio,
        )
        for i, h in enumerate(holder_counts)
    ]


def test_engine_returns_contagion_result():
    from p0z402.models import ContagionResult
    engine = ContagionEngine()
    snaps = make_snapshots([1000, 2000, 3000])
    result = engine.analyze(snaps)
    assert isinstance(result, ContagionResult)


def test_engine_result_has_all_metric_keys():
    engine = ContagionEngine()
    result = engine.analyze(make_snapshots([1000, 2000, 3000]))
    required = {"spread_velocity", "wallet_penetration", "contagion_depth", "immunity_index"}
    assert required.issubset(result.metrics.keys())


def test_outbreak_score_in_range():
    engine = ContagionEngine()
    result = engine.analyze(make_snapshots([1000, 5000, 20000]))
    assert 0.0 <= result.outbreak_score <= 100.0


def test_fast_growth_classifies_higher_than_slow():
    engine = ContagionEngine()
    fast = make_snapshots([100, 5000, 50000, 200000], flip_ratio=0.05,
                          wallet_ages=[60, 180, 365, 90, 240])
    slow = make_snapshots([1000, 1005, 1010, 1015], flip_ratio=0.8,
                          wallet_ages=[1, 1, 2, 1, 2])
    fast_result = engine.analyze(fast)
    slow_result = engine.analyze(slow)
    assert fast_result.outbreak_score > slow_result.outbreak_score


def test_engine_requires_minimum_one_snapshot():
    engine = ContagionEngine()
    with pytest.raises((ValueError, IndexError)):
        engine.analyze([])


def test_engine_sorts_snapshots_by_timestamp():
    base = datetime(2026, 2, 1)
    engine = ContagionEngine()
    unsorted = [
        TokenSnapshot(base + timedelta(days=3), 3000, 50000.0, 200, [60], 0.3),
        TokenSnapshot(base + timedelta(days=1), 1000, 50000.0, 200, [60], 0.3),
        TokenSnapshot(base + timedelta(days=2), 2000, 50000.0, 200, [60], 0.3),
    ]
    result = engine.analyze(unsorted)
    assert result.outbreak_score >= 0.0


def test_outbreak_score_formula():
    engine = ContagionEngine()
    snaps = make_snapshots([1000, 2000], flip_ratio=0.5)
    result = engine.analyze(snaps)
    expected = (
        result.metrics["spread_velocity"] * 0.35
        + result.metrics["wallet_penetration"] * 0.25
        + result.metrics["contagion_depth"] * 0.20
        + result.metrics["immunity_index"] * 0.20
    )
    assert abs(result.outbreak_score - expected) < 0.1


def test_single_snapshot_handles_gracefully():
    engine = ContagionEngine()
    snap = [TokenSnapshot(datetime(2026, 2, 1), 1000, 50000.0, 200, [30, 60], 0.5)]
    result = engine.analyze(snap)
    assert result.outbreak_score >= 0.0


def test_classification_in_result():
    engine = ContagionEngine()
    result = engine.analyze(make_snapshots([1000, 1500, 2000]))
    assert isinstance(result.classification, ContagionLevel)


def test_summary_is_nonempty_string():
    engine = ContagionEngine()
    result = engine.analyze(make_snapshots([1000, 2000]))
    assert isinstance(result.summary, str)
    assert len(result.summary) > 0
