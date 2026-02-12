import pytest
from p0z402.engine import ContagionEngine
from p0z402.models import ContagionLevel


def test_outbreak_90_plus_is_epidemic():
    engine = ContagionEngine()
    assert engine._classify(90.0) == ContagionLevel.EPIDEMIC


def test_outbreak_100_is_epidemic():
    engine = ContagionEngine()
    assert engine._classify(100.0) == ContagionLevel.EPIDEMIC


def test_outbreak_70_is_spreading():
    engine = ContagionEngine()
    assert engine._classify(70.0) == ContagionLevel.SPREADING


def test_outbreak_89_is_spreading():
    engine = ContagionEngine()
    assert engine._classify(89.9) == ContagionLevel.SPREADING


def test_outbreak_50_is_infecting():
    engine = ContagionEngine()
    assert engine._classify(50.0) == ContagionLevel.INFECTING


def test_outbreak_69_is_infecting():
    engine = ContagionEngine()
    assert engine._classify(69.9) == ContagionLevel.INFECTING


def test_outbreak_25_is_dormant():
    engine = ContagionEngine()
    assert engine._classify(25.0) == ContagionLevel.DORMANT


def test_outbreak_49_is_dormant():
    engine = ContagionEngine()
    assert engine._classify(49.9) == ContagionLevel.DORMANT


def test_outbreak_0_is_extinct():
    engine = ContagionEngine()
    assert engine._classify(0.0) == ContagionLevel.EXTINCT


def test_outbreak_24_is_extinct():
    engine = ContagionEngine()
    assert engine._classify(24.9) == ContagionLevel.EXTINCT
