import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    SOLANA_RPC_URL: str = os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com")
    CACHE_TTL: int = int(os.getenv("CACHE_TTL", "300"))
    RATE_LIMIT_RPS: float = float(os.getenv("RATE_LIMIT_RPS", "5"))
