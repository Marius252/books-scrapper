# Books Scraper

A Python web scraper that collects book data (title, price, rating, availability, URL) from
[books.toscrape.com](https://books.toscrape.com) — a sandbox site built for scraping practice —
and exports it to **CSV** with a short **statistical summary**.

## Features
- Follows pagination automatically (`--pages N`)
- Polite scraping: custom User-Agent, delay between requests (`--delay`), timeouts, retry with backoff
- Skips malformed items instead of crashing
- Clear separation: network (`client.py`), parsing (`parser.py`), reporting (`report.py`)
- Parser unit tests that run offline

## Stack
Python 3.10+ · requests · BeautifulSoup4 · pytest

## Usage
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py --pages 3
```
Output: `output/books.csv` and `output/books.txt` (summary).

The summary file contains the number of books, min / median / mean / max price, the cheapest and
most expensive book, how many are in stock, and a rating distribution.

## Tests
```bash
pytest -q
```

## Adapting it
Tell me the target site and the fields you need — the parser module is the only part that changes.
Only scrape sites whose terms and `robots.txt` allow it.
