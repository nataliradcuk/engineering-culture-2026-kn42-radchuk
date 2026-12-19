"""Перевірка доступності сервісу."""

import argparse
import json
from urllib.error import URLError
from urllib.request import urlopen


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    args = parser.parse_args()

    url = args.url.rstrip("/")
    if not url.endswith("/health"):
        url += "/health"

    try:
        with urlopen(url, timeout=5) as response:
            data = json.load(response)
            if response.status == 200 and data.get("status") == "ok":
                print("OK: сервіс працює")
                return 0
    except (URLError, OSError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 1

    print("FAIL: некоректна відповідь сервісу")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
