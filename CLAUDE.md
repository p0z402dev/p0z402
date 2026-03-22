# p0z402 - CLAUDE.md

## What this is

Solana meme token viral contagion engine. Measures spread coefficient across 4 metrics,
classifies tokens EPIDEMIC to EXTINCT.

## Stack

- Python 3.10+ - core engine, CLI, 56+ tests
- Go 1.22 - fast batch CLI
- TypeScript 5.4 - interface/types
- Docker - containerization

## Run tests

```bash
pytest tests/ -v
```

## Key files

- `p0z402/engine.py` - ContagionEngine main class
- `p0z402/models.py` - TokenSnapshot, ContagionResult, ContagionLevel
- `p0z402/metrics/` - 4 analyzers (spread_velocity, penetration, depth, immunity)
- `p0z402/agents/contagion_agent.py` - LLM agent + heuristic fallback
- `cli/main.py` - CLI entrypoint (analyze, batch commands)

## Core logic

Outbreak score = spread_velocity*0.35 + wallet_penetration*0.25 + contagion_depth*0.20 + immunity_index*0.20
