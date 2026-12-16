"""Scrape books.toscrape.com (a sandbox site made for scraping practice) into a CSV + summary."""
import argparse
import time
from pathlib import Path

from scraper.client import fetch
from scraper.parser import Book, find_next_page, parse_books
from scraper.report import build_summary, save_csv

START_URL = "https://books.toscrape.com/catalogue/page-1.html"


def scrape(max_pages: int, delay: float) -> list[Book]:
    books: list[Book] = []
    url: str | None = START_URL
    page = 0
    while url and page < max_pages:
        page += 1
        print(f"Scraping page {page}: {url}")
        html = fetch(url)
        books.extend(parse_books(html, url))
        url = find_next_page(html, url)
        time.sleep(delay)  # be polite: don't hammer the server
    return books


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape books into CSV")
    parser.add_argument("--pages", type=int, default=3, help="number of pages to scrape (max 50)")
    parser.add_argument("--delay", type=float, default=1.0, help="seconds between requests")
    parser.add_argument("--out", type=Path, default=Path("output/books.csv"))
    args = parser.parse_args()

    books = scrape(min(args.pages, 50), args.delay)
    save_csv(books, args.out)
    summary = build_summary(books)
    args.out.with_suffix(".txt").write_text(summary, encoding="utf-8")
    print("\n" + summary)
    print(f"\nSaved {len(books)} rows to {args.out}")


if __name__ == "__main__":
    main()
