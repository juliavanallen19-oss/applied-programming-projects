"""Export all rows of the Supabase `books` table to books.json (sorted by id).

Run with: python export_books.py
Needs SUPABASE_URL and SUPABASE_KEY in the .env file.
"""

import json
import os

from dotenv import load_dotenv
from supabase import create_client

TABLE_NAME = "books"
OUTPUT_FILE = "books.json"

# Supabase returns at most 1000 rows per request, so we fetch in chunks of this size
PAGE_SIZE = 1000

# Same connection setup as main.py
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

if not url or not key:
    raise SystemExit("SUPABASE_URL or SUPABASE_KEY is missing. Check your .env file.")

supabase = create_client(url, key)

# Fetch all rows, one chunk at a time, ordered by id so the file is sorted
rows = []
start = 0
while True:
    response = (
        supabase.table(TABLE_NAME)
        .select("*")
        .order("id")
        .range(start, start + PAGE_SIZE - 1)  # range is inclusive on both ends
        .execute()
    )
    rows.extend(response.data)

    # A chunk smaller than PAGE_SIZE means we reached the end of the table
    if len(response.data) < PAGE_SIZE:
        break
    start += PAGE_SIZE

# Write to a JSON file. ensure_ascii=False keeps characters like "é" readable.
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(rows, f, indent=2, ensure_ascii=False)

print(f"Exported {len(rows)} books to {OUTPUT_FILE}")
