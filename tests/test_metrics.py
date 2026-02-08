import pytest
from datetime import datetime, timedelta
from p0z402.models import TokenSnapshot
from p0z402.metrics.spread_velocity import SpreadVelocityAnalyzer
from p0z402.metrics.penetration import PenetrationAnalyzer
from p0z402.metrics.depth import DepthAnalyzer
from p0z402.metrics.immunity import ImmunityAnalyzer


def make_snapshots(holder_counts, days=None, **kwargs):
    base = datetime(2026, 2, 1)
    days = days or list(range(len(holder_counts)))
    return [
        TokenSnapshot(
            timestamp=base + timedelta(days=d),
            holder_count=h,
            volume_24h=kwargs.get("volume", 50000.0),
            transfer_count=kwargs.get("transfers", 200),
            wallet_ages=kwargs.get("wallet_ages", [30, 60, 90, 120, 180]),
            flip_ratio=kwargs.get("flip_ratio", 0.3),
        )
        for h, d in zip(holder_counts, days)
    ]


# --- SpreadVelocityAnalyzer ---

def test_fast_growth_scores_higher_than_slow():
    fast = make_snapshots([1000, 2000, 4000, 8000], days=[0, 1, 2, 3])
    slow = make_snapshots([1000, 1010, 1020, 1030], days=[0, 1, 2, 3])
    analyzer = SpreadVelocityAnalyzer()
    assert analyzer.calculate(fast) > analyzer.calculate(slow)


def test_no_growth_scores_near_zero():
    flat = make_snapshots([1000, 1000, 1000, 1000], days=[0, 1, 2, 3])
    analyzer = SpreadVelocityAnalyzer()
    assert analyzer.calculate(flat) < 10.0


def test_spread_velocity_capped_at_100():
    explosive = make_snapshots([100, 10000, 100000], days=[0, 1, 2])
    analyzer = SpreadVelocityAnalyzer()
    assert analyzer.calculate(explosive) <= 100.0


def test_spread_velocity_min_zero():
    shrinking = make_snapshots([5000, 4000, 3000], days=[0, 1, 2])
    analyzer = SpreadVelocityAnalyzer()
    assert analyzer.calculate(shrinking) >= 0.0


def test_single_snapshot_returns_zero():
    single = make_snapshots([1000], days=[0])
    analyzer = SpreadVelocityAnalyzer()
    assert analyzer.calculate(single) == 0.0


# --- PenetrationAnalyzer ---

def test_high_new_holders_scores_higher():
    high = make_snapshots([100, 5000], days=[0, 7])
    low = make_snapshots([100, 150], days=[0, 7])
    analyzer = PenetrationAnalyzer()
    assert analyzer.calculate(high) > analyzer.calculate(low)


def test_penetration_capped_at_100():
    snaps = make_snapshots([10, 100000], days=[0, 1])
    analyzer = PenetrationAnalyzer()
    assert analyzer.calculate(snaps) <= 100.0


def test_penetration_returns_float():
    snaps = make_snapshots([1000, 2000], days=[0, 3])
    analyzer = PenetrationAnalyzer()
    result = analyzer.calculate(snaps)
    assert isinstance(result, float)


# --- DepthAnalyzer ---

def test_diverse_wallet_ages_scores_higher():
    diverse = make_snapshots([1000], wallet_ages=[10, 90, 180, 365, 730])
    shallow = make_snapshots([1000], wallet_ages=[1, 2, 3, 1, 2])
    analyzer = DepthAnalyzer()
    assert analyzer.calculate(diverse) > analyzer.calculate(shallow)


def test_depth_capped_at_100():
    snaps = make_snapshots([1000], wallet_ages=[30, 60, 90, 180, 365, 730])
    analyzer = DepthAnalyzer()
    assert analyzer.calculate(snaps) <= 100.0


def test_depth_min_zero():
    snaps = make_snapshots([1000], wallet_ages=[1, 1, 1, 1])
    analyzer = DepthAnalyzer()
    assert analyzer.calculate(snaps) >= 0.0


def test_depth_empty_wallet_ages_returns_default():
    snaps = make_snapshots([1000], wallet_ages=[])
    analyzer = DepthAnalyzer()
    result = analyzer.calculate(snaps)
    assert 0.0 <= result <= 100.0


# --- ImmunityAnalyzer ---

def test_low_flip_ratio_scores_higher():
    holder = make_snapshots([1000], flip_ratio=0.05)
    flipper = make_snapshots([1000], flip_ratio=0.90)
    analyzer = ImmunityAnalyzer()
    assert analyzer.calculate(holder) > analyzer.calculate(flipper)


def test_zero_flip_ratio_is_max_immunity():
    snaps = make_snapshots([1000], flip_ratio=0.0)
    analyzer = ImmunityAnalyzer()
    assert analyzer.calculate(snaps) == 100.0


def test_full_flip_ratio_is_zero_immunity():
    snaps = make_snapshots([1000], flip_ratio=1.0)
    analyzer = ImmunityAnalyzer()
    assert analyzer.calculate(snaps) == 0.0


def test_immunity_returns_float():
    snaps = make_snapshots([1000], flip_ratio=0.5)
    analyzer = ImmunityAnalyzer()
    result = analyzer.calculate(snaps)
    assert isinstance(result, float)
