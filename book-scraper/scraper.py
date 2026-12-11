"""Step 1 & 2: scrape books from books.toscrape.com.

scrape_books(limit) returns a list of dicts with the keys:
title, price, rating, in_stock, url, category, description, image_url
"""

import time

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# The site has 50 listing pages of 20 books each; {} is replaced by the page number
PAGE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

# Seconds to wait after each detail-page request, to be polite to the server
DELAY_SECONDS = 1

# The site stores the rating as a word in the CSS class (e.g. "star-rating Three").
# This lookup turns the word into an integer.
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def get_soup(page_url):
    """Download a page and return it parsed as BeautifulSoup."""
    response = requests.get(page_url, timeout=10)
    response.raise_for_status()      # stop with an error if the request failed (404, 500, ...)
    response.encoding = "utf-8"      # otherwise the "£" sign can come out garbled
    return BeautifulSoup(response.text, "html.parser")


def clean_description(text):
    """Remove the duplicated text and the "...more" ending from a description.

    The page contains the description twice: a truncated copy, then the full text,
    then " ...more". We keep only the full text. Returns None if there is no text.
    """
    if text is None:
        return None

    # 1. Strip whitespace and the trailing "...more"
    text = text.strip()
    if text.endswith("...more"):
        text = text[: -len("...more")].rstrip()

    # 2. Use the first 40 characters as a marker. If the marker shows up again later
    #    (search starts at position 1 so the first copy doesn't match itself),
    #    everything before that second occurrence is the truncated copy: drop it.
    marker = text[:40]
    second_start = text.find(marker, 1) if marker else -1
    if second_start != -1:
        text = text[second_start:]

    # 3. No repeat found: text is returned as it is. Empty text counts as no description.
    return text or None


def scrape_details(book_url):
    """Request one book's detail page and return category, description, image_url."""
    soup = get_soup(book_url)

    # Breadcrumb is: Home > Books > <Category> > <Title>, so the category is the 3rd item
    category = soup.select("ul.breadcrumb li")[2].get_text(strip=True)

    # The description text is the <p> right after the <div id="product_description"> header.
    # Some books have no description, so that header is missing and we store None.
    description = None
    header = soup.select_one("#product_description")
    if header is not None:
        paragraph = header.find_next_sibling("p")
        if paragraph is not None:
            description = clean_description(paragraph.get_text(strip=True))

    # The cover image src is relative (e.g. "../../media/cache/...jpg"),
    # so urljoin turns it into a full URL using the detail page's own address.
    image_src = soup.select_one("#product_gallery img")["src"]
    image_url = urljoin(book_url, image_src)

    return {"category": category, "description": description, "image_url": image_url}


def scrape_card(card, page_url):
    """Turn one book card from a listing page into a dict, plus its detail-page data."""
    link = card.h3.a

    # The full title is in the "title" attribute (the visible text is shortened with "...")
    title = link["title"]

    # The href is relative (e.g. "a-light-in-the-attic_1000/index.html"),
    # so urljoin combines it with the page URL into a full link.
    url = urljoin(page_url, link["href"])

    # Price text looks like "£51.77": drop the "£" and convert to a number
    price = float(card.select_one("p.price_color").text.replace("£", ""))

    # The <p class="star-rating Three"> tag has two classes; the second is the rating word
    rating_word = card.select_one("p.star-rating")["class"][1]
    rating = RATING_MAP[rating_word]

    # Availability text is "In stock" or similar: True if it contains "in stock"
    in_stock = "in stock" in card.select_one("p.availability").text.lower()

    book = {
        "title": title,
        "price": price,
        "rating": rating,
        "in_stock": in_stock,
        "url": url,
    }

    # Second request: the detail page has category, description and cover image
    book.update(scrape_details(url))
    time.sleep(DELAY_SECONDS)

    return book


def scrape_books(limit):
    """Walk through the listing pages and return up to `limit` books."""
    books = []
    page_number = 1

    # Each listing page has 20 books, so keep going to the next page until we have enough
    while len(books) < limit:
        page_url = PAGE_URL.format(page_number)
        soup = get_soup(page_url)

        # Every book on the page lives inside <article class="product_pod">
        cards = soup.select("article.product_pod")
        if not cards:
            break  # no more books on the site

        for card in cards:
            if len(books) >= limit:
                break
            books.append(scrape_card(card, page_url))

        page_number += 1

    return books


if __name__ == "__main__":
    # Quick standalone check: scrape 3 books and print their cleaned descriptions.
    # (The real number of books to scrape is MAX_BOOKS in main.py.)
    results = scrape_books(3)
    print(f"Scraped {len(results)} books\n")
    for book in results:
        print(book["title"])
        print(book["description"])
        print()
