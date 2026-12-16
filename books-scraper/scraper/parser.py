"""Pure parsing functions: HTML in, data out. No network access, so they are easy to test."""
from dataclasses import dataclass
from urllib.parse import urljoin

from bs4 import BeautifulSoup

RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


@dataclass
class Book:
    title: str
    price_gbp: float
    rating: int
    in_stock: bool
    url: str


def parse_price(text: str) -> float:
    """'£51.77' -> 51.77 (also tolerates stray characters before the currency sign)."""
    cleaned = "".join(ch for ch in text if ch.isdigit() or ch == ".")
    return float(cleaned)


def parse_books(html: str, page_url: str) -> list[Book]:
    soup = BeautifulSoup(html, "html.parser")
    books: list[Book] = []
    for card in soup.select("article.product_pod"):
        link = card.select_one("h3 a")
        price = card.select_one("p.price_color")
        rating_tag = card.select_one("p.star-rating")
        if not (link and price and rating_tag):
            continue  # skip malformed cards instead of crashing
        rating_word = next((c for c in rating_tag.get("class", []) if c in RATINGS), None)
        availability = card.select_one("p.instock.availability")
        books.append(
            Book(
                title=link.get("title", link.get_text(strip=True)),
                price_gbp=parse_price(price.get_text()),
                rating=RATINGS.get(rating_word, 0),
                in_stock=bool(availability and "In stock" in availability.get_text()),
                url=urljoin(page_url, link.get("href", "")),
            )
        )
    return books


def find_next_page(html: str, page_url: str) -> str | None:
    soup = BeautifulSoup(html, "html.parser")
    next_link = soup.select_one("li.next a")
    return urljoin(page_url, next_link["href"]) if next_link else None
