# Project: books-scraper (Applied Programming, Nova SBE)

## Goal
Scrape books.toscrape.com, then store the data in a Supabase table.
Deliverable is this GitHub repo.

## Task steps (work through them in order, one at a time)
1. Build the scraper (requests + BeautifulSoup)
2. Verify data flows with 5-10 observations
3. Supabase: create a table, write 1 row, read it back
4. Test the connection (what Supabase needs: URL, key, table name, RLS policy)
5. Merge scraper + Supabase (scraped data gets inserted into the table)
6. Schema: the table structure (columns/types) must match the scraper's output

## Working rules
- I am a student and must understand every step. Before writing code for a step,
  explain in 2-3 sentences what it does and why. Comment the code clearly.
- Do NOT run scripts or install packages yourself. Tell me the command and I run it.
- Never read, print or edit the .env file. Secrets live only there.
  Keep .env in .gitignore; maintain a .env.example with empty values.
- Keep it simple: Python, one small file per step (scraper.py, supabase_test.py, main.py).
- Don't commit or push unless I ask. Suggest commit messages instead.
- Table `books` columns: id, title, price, rating, in_stock, url (unique), scraped_at,
  category, description, image_url (last three are text, nullable).
  Upsert on url so reruns don't create duplicates.
