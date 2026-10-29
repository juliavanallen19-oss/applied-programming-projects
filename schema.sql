-- Schema for the `books` table.
-- Run this in the Supabase SQL Editor (it matches what scraper.py outputs).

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

-- An upsert needs permission to read, insert and update.
create policy "anon can read"   on books for select to anon using (true);
create policy "anon can insert" on books for insert to anon with check (true);
create policy "anon can update" on books for update to anon using (true) with check (true);

-- If you created the table earlier WITHOUT the last three columns,
-- don't rerun the create statement; run this instead:
-- alter table books
--   add column category    text,
--   add column description text,
--   add column image_url   text;
