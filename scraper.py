"""Step 1 & 2: scrape books from books.toscrape.com.

scrape_books() returns a list of dicts with the keys:
title, price, rating, in_stock, url
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/catalogue/page-1.html"

# The site stores the rating as a word in the CSS class (e.g. "star-rating Three").
# This lookup turns the word into an integer.
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def scrape_books(limit=10):
    """Download the first listing page and return up to `limit` books."""
    response = requests.get(BASE_URL, timeout=10)
    response.raise_for_status()      # stop with an error if the request failed (404, 500, ...)
    response.encoding = "utf-8"      # otherwise the "£" sign can come out garbled

    soup = BeautifulSoup(response.text, "html.parser")

    books = []
    # Every book on the page lives inside <article class="product_pod">
    for card in soup.select("article.product_pod")[:limit]:
        link = card.h3.a

        # The full title is in the "title" attribute (the visible text is shortened with "...")
        title = link["title"]

        # The href is relative (e.g. "a-light-in-the-attic_1000/index.html"),
        # so urljoin combines it with the page URL into a full link.
        url = urljoin(BASE_URL, link["href"])

        # Price text looks like "£51.77": drop the "£" and convert to a number
        price = float(card.select_one("p.price_color").text.replace("£", ""))

        # The <p class="star-rating Three"> tag has two classes; the second is the rating word
        rating_word = card.select_one("p.star-rating")["class"][1]
        rating = RATING_MAP[rating_word]

        # Availability text is "In stock" or similar: True if it contains "in stock"
        in_stock = "in stock" in card.select_one("p.availability").text.lower()

        books.append(
            {
                "title": title,
                "price": price,
                "rating": rating,
                "in_stock": in_stock,
                "url": url,
            }
        )

    return books


if __name__ == "__main__":
    # Step 2: print the scraped books so we can check the data looks right
    results = scrape_books()
    print(f"Scraped {len(results)} books\n")
    for book in results:
        print(book)
