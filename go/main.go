package main

import (
	"fmt"
	"hash/fnv"
	"os"
	"strings"
)

func hashToken(addr string) int64 {
	h := fnv.New64a()
	h.Write([]byte(addr))
	return int64(h.Sum64() % (1 << 31))
}

func printBar(score float64) string {
	filled := int(score / 10)
	if filled > 10 {
		filled = 10
	}
	return strings.Repeat("#", filled) + strings.Repeat("-", 10-filled)
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("Usage: p0z402-cli <token_address> [token_address...]")
		os.Exit(1)
	}

	fmt.Println()
	fmt.Println("=== p0z402 -- Patient Zero Engine ===")
	fmt.Println()

	for _, addr := range os.Args[1:] {
		seed := hashToken(addr)
		snaps := generateDemoSnapshots(seed, 14)
		result := Analyze(snaps)

		fmt.Printf("Token:          %s\n", addr)
		fmt.Printf("Classification: %s\n", result.Classification)
		fmt.Printf("Outbreak Score: %.1f / 100\n\n", result.OutbreakScore)
		fmt.Printf("  Spread Velocity    %5.1f  %s\n", result.SpreadVelocity, printBar(result.SpreadVelocity))
		fmt.Printf("  Wallet Penetration %5.1f  %s\n", result.WalletPenetration, printBar(result.WalletPenetration))
		fmt.Printf("  Contagion Depth    %5.1f  %s\n", result.ContagionDepth, printBar(result.ContagionDepth))
		fmt.Printf("  Immunity Index     %5.1f  %s\n\n", result.ImmunityIndex, printBar(result.ImmunityIndex))
		fmt.Printf("  %s\n", result.Summary)
		fmt.Println(strings.Repeat("-", 50))
	}
}
