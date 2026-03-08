export type ContagionLevel =
  | "EPIDEMIC"
  | "SPREADING"
  | "INFECTING"
  | "DORMANT"
  | "EXTINCT";

export interface TokenSnapshot {
  timestamp: Date;
  holderCount: number;
  volume24h: number;
  transferCount: number;
  walletAges: number[];
  flipRatio: number;
  tokenAddress?: string;
}

export interface ContagionMetrics {
  spreadVelocity: number;
  walletPenetration: number;
  contagionDepth: number;
  immunityIndex: number;
}

export interface ContagionResult {
  outbreakScore: number;
  classification: ContagionLevel;
  metrics: ContagionMetrics;
  summary: string;
  tokenAddress?: string;
}
