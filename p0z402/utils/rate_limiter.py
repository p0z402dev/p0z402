import time


class RateLimiter:
    def __init__(self, rps: float = 5.0):
        self._rps = rps
        self._min_interval = 1.0 / rps
        self._last_call = 0.0

    def wait(self) -> None:
        elapsed = time.time() - self._last_call
        if elapsed < self._min_interval:
            time.sleep(self._min_interval - elapsed)
        self._last_call = time.time()
