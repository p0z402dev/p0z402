# Metrics Reference

## Spread Velocity

Rate of new unique holders per day, normalized to 0-100.

- Formula: `min(100, (new_holders_per_day / 1000) * 100)`
- 1000 new holders/day = score of 100
- Requires at least 2 snapshots; single snapshot returns 0

## Wallet Penetration

Growth ratio adjusted for acceleration. Rapid early-stage growth scores higher.

- Formula: `min(100, (growth_ratio / log1p(days)) * 50)`
- High early growth + few days = high penetration score
- Measures breadth of adoption, not just raw size

## Contagion Depth

Diversity of wallet ages across all snapshots. Deep spread = organic, not bot-driven.

- Formula: `min(100, mean_age / 3.65) + min(20, stdev / 10)`
- Mean age of 365 days = base score of 100
- High standard deviation adds up to +20 bonus for age diversity

## Immunity Index

Holder retention ratio. High immunity = resistant to dumps.

- Formula: `max(0, min(100, (1 - avg_flip_ratio) * 100))`
- 0% flippers = 100 immunity
- 100% flippers = 0 immunity
