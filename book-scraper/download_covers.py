"""Download the cover image of every book in books.json into the covers/ folder.

Run export_books.py first to create books.json.
Run with: python download_covers.py
"""

import json
import os
import time

import requests

INPUT_FILE = "books.json"
COVERS_DIR = "covers"

# Seconds to wait after each download, to be polite to the server
DELAY_SECONDS = 0.5

# Read the books exported from Supabase
with open(INPUT_FILE, encoding="utf-8") as f:
    books = json.load(f)

# Create the covers/ folder if it doesn't exist yet
os.makedirs(COVERS_DIR, exist_ok=True)

downloaded = 0
skipped = 0
failed = 0

for book in books:
    # Each cover is saved as <id>.jpg
    path = os.path.join(COVERS_DIR, f"{book['id']}.jpg")

    # Skip files that already exist, so reruns only download what is missing
    if os.path.exists(path):
        skipped += 1
        continue

    # Some rows (e.g. the test row) have no image
    if not book.get("image_url"):
        print(f"No image_url for book {book['id']}, skipping")
        failed += 1
        continue

    try:
        response = requests.get(book["image_url"], timeout=10)
        response.raise_for_status()  # error on 404, 500, ...
    except requests.RequestException as error:
        print(f"Failed to download book {book['id']}: {error}")
        failed += 1
        continue

    # Write the raw image bytes to disk ("wb" = write binary)
    with open(path, "wb") as f:
        f.write(response.content)
    downloaded += 1

    time.sleep(DELAY_SECONDS)

print(f"Done: {downloaded} downloaded, {skipped} already existed, {failed} failed or skipped")
