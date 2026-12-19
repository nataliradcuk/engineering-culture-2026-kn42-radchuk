"""Структуровані логи сервісу."""

import json
import logging
from datetime import datetime, timezone


class JsonFormatter(logging.Formatter):
    """Форматування подій у JSON."""

    def format(self, record: logging.LogRecord) -> str:
        data = {
            "ts": datetime.fromtimestamp(record.created, tz=timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "event": record.getMessage(),
        }
        data.update(getattr(record, "fields", {}))
        return json.dumps(data, ensure_ascii=False)


logger = logging.getLogger("app.observability")
logger.setLevel(logging.INFO)
logger.propagate = False

handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger.handlers.clear()
logger.addHandler(handler)


def log_event(
    event: str,
    level: int = logging.INFO,
    **fields: object,
) -> None:
    """Запис структурованої події."""
    logger.log(level, event, extra={"fields": fields})


requests_total = 0
errors_total = 0
status_codes: dict[str, int] = {}
durations: list[float] = []


def record_request(status: int, duration_ms: float) -> None:
    global requests_total, errors_total

    requests_total += 1

    if status >= 500:
        errors_total += 1

    code = str(status)
    status_codes[code] = status_codes.get(code, 0) + 1
    durations.append(duration_ms)


def get_metrics() -> dict:
    ordered = sorted(durations)
    p95 = 0.0

    if ordered:
        index = (95 * len(ordered) + 99) // 100 - 1
        p95 = ordered[index]

    return {
        "requests_total": requests_total,
        "errors_total": errors_total,
        "status_codes": dict(status_codes),
        "duration_ms_p95": round(p95, 3),
    }
