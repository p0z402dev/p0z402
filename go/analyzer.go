package main

import (
	"math"
	"math/rand"
)

type TokenSnapshot struct {
	HolderCount   int
	Volume24h     float64
	TransferCount int
	FlipRatio     float64
	DaysOffset    int
}

type ContagionResult struct {
	OutbreakScore     float64
	Classification    string
	SpreadVelocity    float64
	WalletPenetration float64
	ContagionDepth    float64
	ImmunityIndex     float64
	Summary           string
}

func calcSpreadVelocity(snaps []TokenSnapshot) float64 {
	if len(snaps) < 2 {
		return 0.0
	}
	first, last := snaps[0], snaps[len(snaps)-1]
	daysElapsed := float64(last.DaysOffset - first.DaysOffset)
	if daysElapsed <= 0 {
		daysElapsed = 1
	}
	growth := float64(last.HolderCount - first.HolderCount)
	if growth <= 0 {
		return 0.0
	}
	dailyRate := growth / daysElapsed
	return math.Min(100.0, (dailyRate/1000.0)*100.0)
}

func calcPenetration(snaps []TokenSnapshot) float64 {
	if len(snaps) < 2 {
		return 0.0
	}
	first, last := snaps[0], snaps[len(snaps)-1]
	if first.HolderCount == 0 {
		return 0.0
	}
	ratio := float64(last.HolderCount-first.HolderCount) / float64(first.HolderCount)
	if ratio <= 0 {
		return 0.0
	}
	days := float64(last.DaysOffset-first.DaysOffset) + 1
	accel := ratio / math.Log1p(days)
	return math.Min(100.0, accel*50.0)
}

func calcImmunity(snaps []TokenSnapshot) float64 {
	if len(snaps) == 0 {
		return 50.0
	}
	total := 0.0
	for _, s := range snaps {
		total += s.FlipRatio
	}
	avg := total / float64(len(snaps))
	return math.Max(0.0, math.Min(100.0, (1.0-avg)*100.0))
}

func classify(score float64) string {
	switch {
	case score >= 90.0:
		return "EPIDEMIC"
	case score >= 70.0:
		return "SPREADING"
	case score >= 50.0:
		return "INFECTING"
	case score >= 25.0:
		return "DORMANT"
	default:
		return "EXTINCT"
	}
}

func generateDemoSnapshots(seed int64, count int) []TokenSnapshot {
	r := rand.New(rand.NewSource(seed))
	startHolders := r.Intn(1500) + 500
	growth := r.Float64()*0.13 + 0.02
	snaps := make([]TokenSnapshot, count)
	for i := 0; i < count; i++ {
		snaps[i] = TokenSnapshot{
			HolderCount:   int(float64(startHolders) * math.Pow(1+growth, float64(i))),
			Volume24h:     r.Float64()*490000 + 10000,
			TransferCount: r.Intn(1950) + 50,
			FlipRatio:     r.Float64()*0.7 + 0.1,
			DaysOffset:    i,
		}
	}
	return snaps
}

func Analyze(snaps []TokenSnapshot) ContagionResult {
	sv := calcSpreadVelocity(snaps)
	wp := calcPenetration(snaps)
	cd := 50.0
	ii := calcImmunity(snaps)
	score := math.Round((sv*0.35+wp*0.25+cd*0.20+ii*0.20)*100) / 100
	level := classify(score)
	summaries := map[string]string{
		"EPIDEMIC":  "Viral explosion detected. Exponential wallet spread in progress.",
		"SPREADING": "Healthy organic adoption. Token gaining new wallets consistently.",
		"INFECTING": "Early traction signal. Growth present but not yet accelerating.",
		"DORMANT":   "Stalled spread. Low new wallet activity.",
		"EXTINCT":   "No spread signal. Meme lifecycle appears over.",
	}
	return ContagionResult{
		OutbreakScore:     score,
		Classification:    level,
		SpreadVelocity:    sv,
		WalletPenetration: wp,
		ContagionDepth:    cd,
		ImmunityIndex:     ii,
		Summary:           summaries[level],
	}
}
