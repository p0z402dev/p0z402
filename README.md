<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=200&section=header&text=p0z402&fontSize=80&fontColor=fff&animation=fadeIn&fontAlignY=38&desc=Patient%20Zero%20%E2%80%94%20Meme%20Contagion%20Engine&descAlignY=55&descSize=20" />
</p>

<p align="center">
  <a href="https://github.com/p0z402/p0z402/actions"><img src="https://github.com/p0z402/p0z402/workflows/CI/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-blue" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/solana-meme--oracle-9945FF" alt="Solana">
  <img src="https://img.shields.io/badge/version-0.2.0-orange" alt="Version">
</p>

<p align="center">
  <em>Every meme coin starts as patient zero. Most die alone. A few go epidemic.</em>
</p>

---

## What is p0z402

p0z402 measures the **viral spread coefficient** of Solana meme tokens. Not price. Not market cap. Contagion.

Named after the epidemiological concept of Patient Zero — the origin case. `P0` = Patient Zero, `Z` = Zero spread baseline, `402` = threshold before going viral.

The engine tracks how a token spreads across wallets the same way epidemiologists track disease through a population: velocity, penetration, depth, and resistance to collapse.

Most tools tell you where a token is. p0z402 tells you where it's going.

---

## Contagion Classification

```
  EPIDEMIC   [90-100]  ##########  viral explosion, exponential wallet spread
  SPREADING  [70-89]   ########    healthy organic adoption
  INFECTING  [50-69]   ######      early traction, gaining wallets
  DORMANT    [25-49]   #####       stalled spread, low new wallet activity
  EXTINCT    [0-24]    ##          no spread signal, meme lifecycle over
```

---

## Architecture

```
TokenSnapshot[] (holder_count, volume, transfers, wallet_ages, flip_ratio)
        |
        v
ContagionEngine
  +-- SpreadVelocityAnalyzer  (weight: 0.35)  new holders/day rate
  +-- PenetrationAnalyzer     (weight: 0.25)  breadth of adoption
  +-- DepthAnalyzer           (weight: 0.20)  wallet age diversity
  +-- ImmunityAnalyzer        (weight: 0.20)  holder retention ratio
        |
        v
ContagionResult
  +-- outbreak_score: float      (0-100)
  +-- classification: str        (EPIDEMIC -> EXTINCT)
  +-- metrics: dict              (4 individual scores)
  +-- summary: str               (AI-generated insight)
        |
        +-> Python API
        +-> Go CLI (batch)
        +-> TypeScript (web)
```

---

## Install

```bash
pip install p0z402
```

Or from source:

```bash
git clone https://github.com/p0z402/p0z402
cd p0z402
pip install -e .
```

---

## Usage

### Python

```python
from p0z402 import ContagionEngine, TokenSnapshot
from datetime import datetime, timedelta

snapshots = [
    TokenSnapshot(
        timestamp=datetime.now() - timedelta(days=7),
        holder_count=1200,
        volume_24h=85000,
        transfer_count=340,
        wallet_ages=[30, 60, 120, 90, 200],
        flip_ratio=0.22,
    ),
    TokenSnapshot(
        timestamp=datetime.now(),
        holder_count=8700,
        volume_24h=420000,
        transfer_count=1850,
        wallet_ages=[7, 30, 60, 14, 90],
        flip_ratio=0.18,
    ),
]

engine = ContagionEngine()
result = engine.analyze(snapshots)

print(f"Classification: {result.classification.value}")
print(f"Outbreak Score: {result.outbreak_score:.1f}/100")
print(f"Summary: {result.summary}")
```

**Output:**
```
Classification: EPIDEMIC
Outbreak Score: 91.3/100
Summary: Viral explosion detected. Strongest signal: spread_velocity (97.5/100). Outbreak score: 91.3.
```

### CLI

```bash
# Single token analysis
p0z402 analyze <TOKEN_ADDRESS>

# Batch ranking
p0z402 batch TOKEN_A TOKEN_B TOKEN_C

# Without LLM
p0z402 analyze <TOKEN_ADDRESS> --no-llm
```

### Go CLI

```bash
cd go
go build -o p0z402-cli .
./p0z402-cli <TOKEN_ADDRESS>
```

### Docker

```bash
docker compose run p0z402 analyze <TOKEN_ADDRESS> --no-llm
```

---

## Metrics

| Metric | Formula | Weight |
|--------|---------|--------|
| Spread Velocity | new holders per day, normalized | 35% |
| Wallet Penetration | growth ratio / log(days), x 50 | 25% |
| Contagion Depth | wallet age mean + diversity bonus | 20% |
| Immunity Index | (1 - avg_flip_ratio) x 100 | 20% |

---

## Configuration

Copy `.env.example` to `.env` and configure:

```env
ANTHROPIC_API_KEY=your_key_here   # optional, enables LLM summaries
SOLANA_RPC_URL=https://api.mainnet-beta.solana.com
CACHE_TTL=300
RATE_LIMIT_RPS=5
```

All fields are optional. The engine runs fully in heuristic mode without any API key.

---

## Development

```bash
pip install -e .
pytest tests/ -v
ruff check p0z402/ cli/
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for adding new metrics.

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=20,11,6&height=120&section=footer" />
</p>
