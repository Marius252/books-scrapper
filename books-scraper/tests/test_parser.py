from scraper.parser import find_next_page, parse_books, parse_price
from scraper.report import build_summary

PAGE = """
<html><body>
<article class="product_pod">
  <p class="star-rating Three"></p>
  <h3><a href="a-light-in-the-attic_1000/index.html" title="A Light in the Attic">A Light in the ...</a></h3>
  <div class="product_price">
    <p class="price_color">£51.77</p>
    <p class="instock availability"><i class="icon-ok"></i> In stock </p>
  </div>
</article>
<article class="product_pod">
  <p class="star-rating One"></p>
  <h3><a href="tipping-the-velvet_999/index.html" title="Tipping the Velvet">Tipping the ...</a></h3>
  <div class="product_price">
    <p class="price_color">Â£53.74</p>
    <p class="instock availability">Out of stock</p>
  </div>
</article>
<article class="product_pod"><h3>broken card without price</h3></article>
<ul class="pager"><li class="next"><a href="page-2.html">next</a></li></ul>
</body></html>
"""
URL = "https://books.toscrape.com/catalogue/page-1.html"


def test_parse_price_handles_encoding_noise():
    assert parse_price("£51.77") == 51.77
    assert parse_price("Â£53.74") == 53.74


def test_parse_books_extracts_fields_and_skips_broken_cards():
    books = parse_books(PAGE, URL)
    assert len(books) == 2
    first, second = books
    assert first.title == "A Light in the Attic"
    assert first.price_gbp == 51.77 and first.rating == 3 and first.in_stock is True
    assert first.url == "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    assert second.in_stock is False and second.rating == 1


def test_find_next_page():
    assert find_next_page(PAGE, URL) == "https://books.toscrape.com/catalogue/page-2.html"
    assert find_next_page("<html></html>", URL) is None


def test_summary():
    text = build_summary(parse_books(PAGE, URL))
    assert "Books scraped: 2" in text and "In stock: 1 / 2" in text
