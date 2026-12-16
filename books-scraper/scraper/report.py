import csv
from collections import Counter
from pathlib import Path
from statistics import mean, median

from scraper.parser import Book


def save_csv(books: list[Book], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["title", "price_gbp", "rating", "in_stock", "url"])
        for b in books:
            writer.writerow([b.title, f"{b.price_gbp:.2f}", b.rating, b.in_stock, b.url])


def build_summary(books: list[Book]) -> str:
    if not books:
        return "No books scraped."
    prices = [b.price_gbp for b in books]
    ratings = Counter(b.rating for b in books)
    cheapest = min(books, key=lambda b: b.price_gbp)
    priciest = max(books, key=lambda b: b.price_gbp)
    lines = [
        f"Books scraped: {len(books)}",
        f"Price (GBP): min {min(prices):.2f} | median {median(prices):.2f} | "
        f"mean {mean(prices):.2f} | max {max(prices):.2f}",
        f"Cheapest: {cheapest.title} ({cheapest.price_gbp:.2f})",
        f"Most expensive: {priciest.title} ({priciest.price_gbp:.2f})",
        f"In stock: {sum(b.in_stock for b in books)} / {len(books)}",
        "Ratings: " + ", ".join(f"{star}★ x{ratings.get(star, 0)}" for star in range(5, 0, -1)),
    ]
    return "\n".join(lines)
