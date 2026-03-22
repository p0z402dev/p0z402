# Scoring System

p0z402 uses a weighted composite of 4 metrics to produce an Outbreak Score (0-100).

## Formula

```
outbreak_score = (spread_velocity    x 0.35)
               + (wallet_penetration x 0.25)
               + (contagion_depth    x 0.20)
               + (immunity_index     x 0.20)
```

## Classification Thresholds

| Score   | Level     | Meaning                                    |
|---------|-----------|--------------------------------------------|
| 90-100  | EPIDEMIC  | Viral explosion, exponential wallet spread |
| 70-89   | SPREADING | Healthy organic adoption                   |
| 50-69   | INFECTING | Early traction, gaining wallets            |
| 25-49   | DORMANT   | Stalled spread, low activity               |
| 0-24    | EXTINCT   | No spread signal                           |
