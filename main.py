"""Step 5: scrape books and save them to Supabase.

Run with: python main.py
Needs SUPABASE_URL and SUPABASE_KEY in the .env file.
"""

import os
from datetime import datetime, timezone

from dotenv import load_dotenv
from supabase import create_client

from scraper import scrape_books

TABLE_NAME = "books"

# How many books to scrape. Change this number to scrape more or fewer.
MAX_BOOKS = 50

# Same connection setup as supabase_test.py
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

if not url or not key:
    raise SystemExit("SUPABASE_URL or SUPABASE_KEY is missing. Check your .env file.")

supabase = create_client(url, key)

# 1. Scrape: a list of dicts with title, price, rating, in_stock, url
books = scrape_books(MAX_BOOKS)
print(f"Scraped {len(books)} books")

# 2. Add a timestamp to every book. The database default only applies to new rows,
#    so we set it here to make reruns update scraped_at too.
now = datetime.now(timezone.utc).isoformat()
for book in books:
    book["scraped_at"] = now

# 3. Upsert all books in one request. A book whose url already exists is updated,
#    not duplicated (this is why url is UNIQUE in the table).
response = supabase.table(TABLE_NAME).upsert(books, on_conflict="url").execute()

# Supabase returns the rows it saved, so we can count them
print(f"Saved {len(response.data)} books to Supabase")
