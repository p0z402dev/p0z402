import pytest
from datetime import datetime, timedelta
from p0z402.models import TokenSnapshot, ContagionResult, ContagionLevel
from p0z402.agents.contagion_agent import ContagionAgent


def make_snaps(counts, flip=0.3):
    base = datetime(2026, 2, 1)
    return [
        TokenSnapshot(base + timedelta(days=i), h, 50000.0, 200, [60, 120, 180], flip)
        for i, h in enumerate(counts)
    ]


def test_agent_analyze_returns_contagion_result():
    agent = ContagionAgent()
    result = agent.analyze(make_snaps([1000, 3000, 9000]))
    assert isinstance(result, ContagionResult)


def test_agent_works_without_api_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    agent = ContagionAgent()
    result = agent.analyze(make_snaps([1000, 2000]))
    assert result.outbreak_score >= 0.0


def test_agent_heuristic_summary_nonempty():
    agent = ContagionAgent(use_llm=False)
    result = agent.analyze(make_snaps([1000, 2000, 5000]))
    assert len(result.summary) > 20


def test_agent_epidemic_token_has_high_score():
    agent = ContagionAgent(use_llm=False)
    explosive = make_snaps([100, 5000, 50000, 300000], flip=0.02)
    result = agent.analyze(explosive)
    assert result.outbreak_score > 50.0


def test_agent_extinct_token_has_low_score():
    agent = ContagionAgent(use_llm=False)
    dead = make_snaps([5000, 4900, 4800, 4700], flip=0.95)
    result = agent.analyze(dead)
    assert result.outbreak_score < 50.0


def test_agent_classification_is_contagion_level():
    agent = ContagionAgent(use_llm=False)
    result = agent.analyze(make_snaps([1000, 2000]))
    assert isinstance(result.classification, ContagionLevel)


def test_agent_metrics_all_in_range():
    agent = ContagionAgent(use_llm=False)
    result = agent.analyze(make_snaps([1000, 2000, 3000]))
    for key, val in result.metrics.items():
        assert 0.0 <= val <= 100.0, f"{key} out of range: {val}"


def test_agent_token_address_propagated():
    agent = ContagionAgent(use_llm=False)
    snaps = make_snaps([1000, 2000])
    result = agent.analyze(snaps, token_address="So11111111111111111111111111111111111111112")
    assert result.token_address == "So11111111111111111111111111111111111111112"


def test_agent_cache_hit_returns_same_result():
    agent = ContagionAgent(use_llm=False)
    snaps = make_snaps([1000, 2000])
    r1 = agent.analyze(snaps, token_address="TEST_TOKEN")
    r2 = agent.analyze(snaps, token_address="TEST_TOKEN")
    assert r1.outbreak_score == r2.outbreak_score


def test_agent_different_tokens_dont_share_cache():
    agent = ContagionAgent(use_llm=False)
    snaps_a = make_snaps([1000, 5000])
    snaps_b = make_snaps([1000, 1010])
    r_a = agent.analyze(snaps_a, token_address="TOKEN_A")
    r_b = agent.analyze(snaps_b, token_address="TOKEN_B")
    assert r_a.outbreak_score != r_b.outbreak_score
