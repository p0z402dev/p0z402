# Python API Reference

## ContagionEngine

```python
from p0z402 import ContagionEngine, TokenSnapshot

engine = ContagionEngine()
result = engine.analyze(snapshots)

print(result.outbreak_score)      # float 0-100
print(result.classification)      # ContagionLevel enum
print(result.metrics)             # dict with 4 metric scores
print(result.summary)             # str explanation
```

## ContagionAgent (with LLM)

```python
from p0z402.agents import ContagionAgent

agent = ContagionAgent(use_llm=True)  # uses ANTHROPIC_API_KEY if set
result = agent.analyze(snapshots, token_address="TokenCA...")
```

## TokenSnapshot

```python
from p0z402 import TokenSnapshot
from datetime import datetime

snap = TokenSnapshot(
    timestamp=datetime.now(),
    holder_count=5000,
    volume_24h=250000.0,
    transfer_count=840,
    wallet_ages=[30, 60, 90, 180],  # days since wallet creation
    flip_ratio=0.25,                # 0.0 = all holders, 1.0 = all flippers
    token_address="CA...",          # optional
)
```

## ContagionLevel

```python
from p0z402 import ContagionLevel

ContagionLevel.EPIDEMIC    # 90-100
ContagionLevel.SPREADING   # 70-89
ContagionLevel.INFECTING   # 50-69
ContagionLevel.DORMANT     # 25-49
ContagionLevel.EXTINCT     # 0-24
```
