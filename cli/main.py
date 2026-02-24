import click
from datetime import datetime, timedelta
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from p0z402.agents.contagion_agent import ContagionAgent
from p0z402.models import TokenSnapshot

console = Console()


def _demo_snapshots(token_address: str) -> list:
    import random
    rng = random.Random(hash(token_address) % 2**31)
    base = datetime.now() - timedelta(days=14)
    start_holders = rng.randint(500, 2000)
    growth = rng.uniform(0.02, 0.15)
    snaps = []
    for i in range(14):
        holders = int(start_holders * ((1 + growth) ** i))
        snaps.append(TokenSnapshot(
            timestamp=base + timedelta(days=i),
            holder_count=holders,
            volume_24h=rng.uniform(10000, 500000),
            transfer_count=rng.randint(50, 2000),
            wallet_ages=[rng.randint(1, 730) for _ in range(20)],
            flip_ratio=rng.uniform(0.1, 0.8),
            token_address=token_address,
        ))
    return snaps


@click.group()
def main():
    """p0z402 — Patient Zero Meme Contagion Engine"""


@main.command()
@click.argument("token_address")
@click.option("--no-llm", is_flag=True, help="Disable LLM enrichment")
def analyze(token_address: str, no_llm: bool):
    """Analyze viral spread coefficient of a Solana meme token."""
    agent = ContagionAgent(use_llm=not no_llm)
    with console.status("[bold green]Analyzing contagion signal..."):
        snaps = _demo_snapshots(token_address)
        result = agent.analyze(snaps, token_address=token_address)

    level_colors = {
        "EPIDEMIC": "red bold",
        "SPREADING": "green bold",
        "INFECTING": "yellow bold",
        "DORMANT": "blue",
        "EXTINCT": "dim",
    }
    color = level_colors.get(result.classification.value, "white")

    console.print(Panel(
        f"[{color}]{result.classification.value}[/{color}]  "
        f"[white]Outbreak Score: {result.outbreak_score:.1f}/100[/white]",
        title=f"[bold]p0z402 | {token_address[:8]}...[/bold]",
    ))

    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Metric", style="dim")
    table.add_column("Score", justify="right")
    table.add_column("Signal", justify="left")
    for metric, score in result.metrics.items():
        bar = "#" * int(score / 10) + "-" * (10 - int(score / 10))
        table.add_row(metric.replace("_", " ").title(), f"{score:.1f}", bar)
    console.print(table)
    console.print(f"\n[italic]{result.summary}[/italic]")


@main.command()
@click.argument("token_addresses", nargs=-1, required=True)
def batch(token_addresses: tuple):
    """Batch analyze multiple tokens and rank by outbreak score."""
    agent = ContagionAgent(use_llm=False)
    results = []
    for addr in token_addresses:
        snaps = _demo_snapshots(addr)
        r = agent.analyze(snaps, token_address=addr)
        results.append((addr, r))

    results.sort(key=lambda x: x[1].outbreak_score, reverse=True)
    table = Table(title="Contagion Rankings", show_header=True, header_style="bold magenta")
    table.add_column("Rank")
    table.add_column("Token")
    table.add_column("Score", justify="right")
    table.add_column("Classification")
    for i, (addr, r) in enumerate(results, 1):
        table.add_row(str(i), addr[:12] + "...", f"{r.outbreak_score:.1f}", r.classification.value)
    console.print(table)


if __name__ == "__main__":
    main()
