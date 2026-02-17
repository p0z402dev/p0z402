from typing import Optional
from p0z402.engine import ContagionEngine
from p0z402.models import TokenSnapshot, ContagionResult
from p0z402.utils.cache import TTLCache
from p0z402.utils.config import Config


class ContagionAgent:
    def __init__(self, use_llm: bool = True):
        self._engine = ContagionEngine()
        self._cache = TTLCache(ttl=Config.CACHE_TTL)
        self._use_llm = use_llm and bool(Config.ANTHROPIC_API_KEY)
        self._client = None
        if self._use_llm:
            try:
                import anthropic
                self._client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)
            except Exception:
                self._use_llm = False

    def analyze(self, snapshots: list, token_address: Optional[str] = None) -> ContagionResult:
        cache_key = token_address or str(id(snapshots[0]))
        cached = self._cache.get(cache_key)
        if cached is not None:
            return cached

        result = self._engine.analyze(snapshots)

        if self._use_llm and self._client:
            try:
                result = self._enrich_with_llm(result)
            except Exception:
                pass

        result.token_address = token_address
        self._cache.set(cache_key, result)
        return result

    def _enrich_with_llm(self, result: ContagionResult) -> ContagionResult:
        prompt = (
            f"Solana meme token contagion analysis:\n"
            f"Outbreak score: {result.outbreak_score:.1f}/100\n"
            f"Classification: {result.classification.value}\n"
            f"Metrics: {result.metrics}\n\n"
            f"Write a 1-sentence trader-facing insight about this token's viral spread. "
            f"Be direct, no fluff."
        )
        message = self._client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=100,
            messages=[{"role": "user", "content": prompt}],
        )
        result.summary = message.content[0].text.strip()
        return result
