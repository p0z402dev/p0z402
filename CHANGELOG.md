# Changelog

All notable changes to p0z402 are documented here.

## [0.2.0] - 2026-04-07

### Added
- TypeScript `ContagionEngine` interface and type definitions
- Docker and docker-compose support
- GitHub Actions CI matrix: Python 3.10, 3.11, 3.12
- Batch analysis CLI command

### Changed
- `ImmunityAnalyzer` now averages flip_ratio across all snapshots
- Improved `_summarize` to highlight the strongest metric signal

## [0.1.1] - 2026-03-15

### Added
- `ContagionAgent` with LLM enrichment and TTL cache
- CLI `analyze` command with Rich output
- Go CLI analyzer with `generateDemoSnapshots`

### Fixed
- `DepthAnalyzer` now handles empty `wallet_ages` gracefully

## [0.1.0] - 2026-02-12

### Added
- Core `ContagionEngine` with 4 metric analyzers
- `TokenSnapshot` and `ContagionResult` models
- 5-level classification: EPIDEMIC to EXTINCT
- Initial test suite (56 tests)
