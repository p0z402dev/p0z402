# Contributing to p0z402

## Setup

```bash
git clone https://github.com/p0z402/p0z402
cd p0z402
pip install -e .
pip install pytest pytest-cov ruff
```

## Running tests

```bash
pytest tests/ -v
```

## Code style

```bash
ruff check p0z402/ cli/
```

## Pull request process

1. Fork the repo
2. Create a branch: `feature/your-feature`
3. Add tests for new functionality
4. Ensure all tests pass
5. Open a PR against `main`

## Adding a new metric

1. Create `p0z402/metrics/your_metric.py` with a class implementing `calculate(snapshots) -> float`
2. Register it in `p0z402/metrics/__init__.py`
3. Add it to `ContagionEngine.analyze()` in `engine.py`
4. Update the `outbreak_score` weights to sum to 1.0
5. Add 5+ tests in `tests/test_metrics.py`

## Contributors

- p0z402dev
- devkael
- solvex_r
