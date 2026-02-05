import pytest
from datetime import datetime, timedelta
from p0z402.models import TokenSnapshot, ContagionResult, ContagionLevel


def make_snapshot(holder_count=1000, volume=50000.0, transfers=200,
                  wallet_ages=None, flip_ratio=0.3, days_offset=0):
    ts = datetime(2026, 2, 1) + timedelta(days=days_offset)
    return TokenSnapshot(
        timestamp=ts,
        holder_count=holder_count,
        volume_24h=volume,
        transfer_count=transfers,
        wallet_ages=wallet_ages or [30, 60, 90, 120, 180],
        flip_ratio=flip_ratio,
    )


def test_token_snapshot_creation():
    snap = make_snapshot()
    assert snap.holder_count == 1000
    assert snap.volume_24h == 50000.0
    assert snap.transfer_count == 200
    assert isinstance(snap.timestamp, datetime)


def test_token_snapshot_wallet_ages_default():
    snap = make_snapshot()
    assert isinstance(snap.wallet_ages, list)
    assert len(snap.wallet_ages) > 0


def test_token_snapshot_flip_ratio_bounds():
    snap = make_snapshot(flip_ratio=0.0)
    assert snap.flip_ratio == 0.0
    snap2 = make_snapshot(flip_ratio=1.0)
    assert snap2.flip_ratio == 1.0


def test_token_snapshot_rejects_negative_holders():
    with pytest.raises((ValueError, TypeError)):
        TokenSnapshot(
            timestamp=datetime.now(),
            holder_count=-1,
            volume_24h=1000.0,
            transfer_count=10,
            wallet_ages=[30],
            flip_ratio=0.1,
        )


def test_contagion_level_enum_values():
    assert ContagionLevel.EPIDEMIC.value == "EPIDEMIC"
    assert ContagionLevel.SPREADING.value == "SPREADING"
    assert ContagionLevel.INFECTING.value == "INFECTING"
    assert ContagionLevel.DORMANT.value == "DORMANT"
    assert ContagionLevel.EXTINCT.value == "EXTINCT"


def test_contagion_level_all_five_exist():
    levels = [l.value for l in ContagionLevel]
    assert set(levels) == {"EPIDEMIC", "SPREADING", "INFECTING", "DORMANT", "EXTINCT"}


def test_contagion_result_creation():
    result = ContagionResult(
        outbreak_score=75.0,
        classification=ContagionLevel.SPREADING,
        metrics={"spread_velocity": 80.0, "wallet_penetration": 70.0,
                 "contagion_depth": 65.0, "immunity_index": 75.0},
        summary="Token is spreading organically.",
    )
    assert result.outbreak_score == 75.0
    assert result.classification == ContagionLevel.SPREADING
    assert "spread_velocity" in result.metrics


def test_contagion_result_metrics_keys():
    result = ContagionResult(
        outbreak_score=50.0,
        classification=ContagionLevel.INFECTING,
        metrics={"spread_velocity": 50.0, "wallet_penetration": 50.0,
                 "contagion_depth": 50.0, "immunity_index": 50.0},
        summary="Early signal.",
    )
    required_keys = {"spread_velocity", "wallet_penetration", "contagion_depth", "immunity_index"}
    assert required_keys.issubset(result.metrics.keys())


def test_contagion_result_score_range():
    result = ContagionResult(
        outbreak_score=91.5,
        classification=ContagionLevel.EPIDEMIC,
        metrics={"spread_velocity": 95.0, "wallet_penetration": 90.0,
                 "contagion_depth": 88.0, "immunity_index": 92.0},
        summary="Viral explosion detected.",
    )
    assert 0.0 <= result.outbreak_score <= 100.0


def test_snapshots_can_be_sorted_by_timestamp():
    snaps = [make_snapshot(days_offset=i) for i in [3, 1, 2, 0]]
    sorted_snaps = sorted(snaps, key=lambda s: s.timestamp)
    timestamps = [s.timestamp for s in sorted_snaps]
    assert timestamps == sorted(timestamps)
