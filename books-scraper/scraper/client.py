import time

import requests

HEADERS = {"User-Agent": "portfolio-books-scraper/1.0 (learning project)"}


def fetch(url: str, retries: int = 3, delay: float = 1.0) -> str:
    """GET a page with a timeout and simple retry/backoff."""
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            response.raise_for_status()
            response.encoding = "utf-8"
            return response.text
        except requests.RequestException as exc:
            last_error = exc
            time.sleep(delay * attempt)  # back off a little more each time
    raise RuntimeError(f"Failed to fetch {url} after {retries} attempts") from last_error
