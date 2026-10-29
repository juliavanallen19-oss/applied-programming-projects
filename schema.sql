-- Schema for the `books` table (final state of the project).
-- Run this in the Supabase SQL Editor. It matches what scraper.py outputs.

create table books (
  id          bigint generated always as identity primary key,
  title       text not null,
  price       numeric(6,2),
  rating      smallint check (rating between 1 and 5),
  in_stock    boolean,
  url         text not null unique,   -- unique: main.py upserts on this column
  scraped_at  timestamptz not null default now(),
  category    text,
  description text,
  image_url   text
);

-- Row Level Security: blocks every request unless a policy allows it.
alter table books enable row level security;

-- Read-only for the public (anon / publishable) key: anyone can read the books,
-- but with no insert, update or delete policy nobody can change them.
create policy "anon can read" on books for select to anon using (true);


-- ---------------------------------------------------------------------------
-- To RE-SCRAPE (python main.py) the upsert needs write access.
-- Add these two policies temporarily, run main.py, then drop them again.
-- ---------------------------------------------------------------------------

-- Add (before scraping):
-- create policy "anon can insert" on books for insert to anon with check (true);
-- create policy "anon can update" on books for update to anon using (true) with check (true);

-- Drop (after scraping):
-- drop policy "anon can insert" on books;
-- drop policy "anon can update" on books;
