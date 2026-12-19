"""Вікно останніх звернень до списку записів."""

from __future__ import annotations

import time

WINDOW_SECONDS = 90
SAMPLE_EVERY = 3


class RecentWindow:
    def __init__(self) -> None:
        self._started = time.monotonic()
        self._seen: list[int] = []
        self._calls = 0

    def observe(self, count: int) -> float | None:
        """Записати розмір списку та періодично повернути середнє."""
        now = time.monotonic()

        if now - self._started >= WINDOW_SECONDS:
            self._seen.clear()
            self._started = now

        self._calls += 1
        self._seen.append(count)

        if self._calls % SAMPLE_EVERY:
            return None

        return round(sum(self._seen) / len(self._seen), 2)


window = RecentWindow()
