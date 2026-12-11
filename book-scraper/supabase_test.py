"""Step 3 & 4: test the Supabase connection.

Upserts one test row into the `books` table, then reads it back.
Needs SUPABASE_URL and SUPABASE_KEY in the .env file.
"""

import os

from dotenv import load_dotenv
from supabase import create_client

TABLE_NAME = "books"

# Read the variables from .env into the environment
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

# Fail early with a clear message if something is missing
if not url or not key:
    raise SystemExit("SUPABASE_URL or SUPABASE_KEY is missing. Check your .env file.")

# Connect to Supabase
supabase = create_client(url, key)

# A fake book with the same fields the scraper produces.
# id and scraped_at are not set here: the database fills them in itself.
test_book = {
    "title": "Test Book",
    "price": 9.99,
    "rating": 3,
    "in_stock": True,
    "url": "https://books.toscrape.com/catalogue/test-book_0/index.html",
}

# Upsert = insert, or update if a row with the same url already exists.
# on_conflict="url" is why the url column must be UNIQUE.
supabase.table(TABLE_NAME).upsert(test_book, on_conflict="url").execute()
print("Row written.")

# Read it back by filtering on the url
response = (
    supabase.table(TABLE_NAME)
    .select("*")
    .eq("url", test_book["url"])
    .execute()
)
print("Row read back:")
print(response.data)
