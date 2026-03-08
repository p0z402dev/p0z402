import { TokenSnapshot, ContagionResult, ContagionLevel, ContagionMetrics } from "./types";

export class ContagionEngine {
  analyze(snapshots: TokenSnapshot[]): ContagionResult {
    if (snapshots.length === 0) throw new Error("At least one snapshot required");
    const sorted = [...snapshots].sort((a, b) => a.timestamp.getTime() - b.timestamp.getTime());
    const metrics: ContagionMetrics = {
      spreadVelocity: this.calcSpreadVelocity(sorted),
      walletPenetration: this.calcPenetration(sorted),
      contagionDepth: this.calcDepth(sorted),
      immunityIndex: this.calcImmunity(sorted),
    };
    const outbreakScore = parseFloat((
      metrics.spreadVelocity * 0.35 +
      metrics.walletPenetration * 0.25 +
      metrics.contagionDepth * 0.20 +
      metrics.immunityIndex * 0.20
    ).toFixed(2));
    const classification = this.classify(outbreakScore);
    return {
      outbreakScore,
      classification,
      metrics,
      summary: this.summarize(outbreakScore, classification, metrics),
    };
  }

  private calcSpreadVelocity(snaps: TokenSnapshot[]): number {
    if (snaps.length < 2) return 0;
    const first = snaps[0], last = snaps[snaps.length - 1];
    const days = Math.max(1, (last.timestamp.getTime() - first.timestamp.getTime()) / 86400000);
    const growth = last.holderCount - first.holderCount;
    if (growth <= 0) return 0;
    return Math.min(100, (growth / days / 1000) * 100);
  }

  private calcPenetration(snaps: TokenSnapshot[]): number {
    if (snaps.length < 2) return 0;
    const first = snaps[0], last = snaps[snaps.length - 1];
    if (first.holderCount === 0) return 0;
    const ratio = (last.holderCount - first.holderCount) / first.holderCount;
    if (ratio <= 0) return 0;
    const days = Math.max(1, (last.timestamp.getTime() - first.timestamp.getTime()) / 86400000);
    return Math.min(100, (ratio / Math.log1p(days)) * 50);
  }

  private calcDepth(snaps: TokenSnapshot[]): number {
    const ages = snaps.flatMap(s => s.walletAges);
    if (ages.length === 0) return 50;
    const mean = ages.reduce((a, b) => a + b, 0) / ages.length;
    return Math.min(100, mean / 3.65);
  }

  private calcImmunity(snaps: TokenSnapshot[]): number {
    if (snaps.length === 0) return 50;
    const avg = snaps.reduce((s, snap) => s + snap.flipRatio, 0) / snaps.length;
    return Math.max(0, Math.min(100, (1 - avg) * 100));
  }

  private classify(score: number): ContagionLevel {
    if (score >= 90) return "EPIDEMIC";
    if (score >= 70) return "SPREADING";
    if (score >= 50) return "INFECTING";
    if (score >= 25) return "DORMANT";
    return "EXTINCT";
  }

  private summarize(score: number, level: ContagionLevel, metrics: ContagionMetrics): string {
    const entries = Object.entries(metrics) as [string, number][];
    const top = entries.sort(([, a], [, b]) => b - a)[0][0];
    const labels: Record<ContagionLevel, string> = {
      EPIDEMIC: "Viral explosion detected.",
      SPREADING: "Healthy organic adoption in progress.",
      INFECTING: "Early traction signal forming.",
      DORMANT: "Stalled spread. Watch for catalyst.",
      EXTINCT: "No spread signal. Meme lifecycle appears over.",
    };
    return `${labels[level]} Strongest signal: ${top} (${score.toFixed(1)}/100).`;
  }
}
