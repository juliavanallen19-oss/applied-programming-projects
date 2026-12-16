# Bookmark: Books to Scrape

![Bookmark: a shelf of 50 scraped books with search, category filter and tabs for favorites and read books](docs/screenshots/book-scraper_shelf.jpg)

> **If the page shows "The books could not be loaded":** the data lives in a free Supabase
> project, which pauses when nobody uses it. This is a limit of the free plan, not a bug.
> The screenshots in this README and the file [`books.json`](books.json) show the data.
> See [Limitations](#limitations-and-assistance).

## Purpose

This project collects book data from a website, stores it in a database and shows it in a
web page. A Python scraper reads 50 books from books.toscrape.com (title, price, rating,
stock, category, description and cover image) and saves them in a Supabase table. A single
page called **Bookmark** reads that table and shows the books as a shelf that you can
search, filter and sort.

I built it for the class "Connecting data" on 28 Oct 2026. The task had six steps:

1. Build the scraper.
2. Check that data comes through, with 5-10 books.
3. Write one row to Supabase and read it back.
4. Test what Supabase needs for the connection to work.
5. Merge the scraper with Supabase, so the scraped books go into the table.
6. Make the table structure (the schema) match what the scraper outputs.

The class test used 10 books. I then extended the scraper to 50 books and added a
category, description and cover image for each one, because I wanted more options in my
Bookmark interface.

## Data collection

**Data source:** [books.toscrape.com](https://books.toscrape.com), a demo bookshop built
for practising web scraping. Its prices and ratings are randomly assigned and not real.

`scraper.py` collects the data with `requests` (downloads a page) and BeautifulSoup
(finds the right parts in the page's HTML), in two steps:

1. It opens the listing pages (20 books per page) and reads each book's title, price,
   rating, stock status and link.
2. For each book it opens the book's own page and reads the category, the description and
   the link to the cover image.

Before saving, the values are cleaned so they fit the table: the price "£51.77" becomes the
number 51.77, the rating word "Three" becomes 3, and the description loses a duplicated
shortened copy and the "...more" at the end.

The scraper waits 1 second after each book page, to avoid putting load on the site. The
number of books is set by `MAX_BOOKS = 50` in `main.py`, so a full run takes about a minute.

## Data persistence

| What | Where | Why |
|---|---|---|
| The 50 books (10 columns) | a table called `books` in Supabase, a free cloud database | The data lives separately from the code. Running the scraper again updates the table without changing any file, and both the Python scripts and the web page can read it. |
| A snapshot of the table | [`books.json`](books.json) in this repository, created by `export_books.py` | A copy of the data that stays readable while Supabase is paused. In my final check it was byte-identical to the live table. `download_covers.py` also reads it. |
| Your favorites, read books, light/dark mode and grid/list layout | your own browser (`localStorage`, keys starting with `bookmark:`) | Personal marks stay on your computer. Nobody else sees them, and the Supabase table can stay read-only. |
| Cover images (optional) | `covers/<id>.jpg` on your own computer, created by `download_covers.py` | A local copy of the covers. Not in the repository: the files are generated, and the page loads the covers directly from books.toscrape.com. |

`main.py` saves with an **upsert** on the `url` column: a book that is already in the table
is updated instead of added a second time, so running it twice still gives 50 rows. The
columns are described in [Table schema](#table-schema).

To remove a favorite or read mark, click the heart or the check on the book again. To
remove all your marks and settings at once, clear the site data for the page in your browser.

## User interaction

Open `index.html` in a browser, for example by double-clicking it. The page loads the books
from Supabase and shows them as a shelf of covers with title, category, star rating and price.

- **Search:** type in the search field at the top. It searches titles and descriptions.
- **Filter:** on the left, filter by category (tick one or more; a search field helps to
  find one), by price (a slider for the minimum and maximum) and by minimum rating (1-5
  stars). "Reset all filters" clears them.
- **Sort:** shelf order, title A to Z, price low to high or high to low, or highest rated.
- **Layout:** switch between a grid of covers and a list with the icons next to the sort menu.
- **Book details:** click a book. A panel opens on the right with the cover, price, stock
  status, full description and four similar books. The × closes it. "Open full page" shows
  the same details as a page of its own, with "All books" to go back.
- **Favorites and read books:** click the heart or the check on a book, or the buttons in
  its detail panel. The tabs "Favorites" and "Read" show only those books. Click again to
  remove the mark.
- **Dark mode:** the moon button at the top right.

![Detail panel for "Sapiens" open next to the shelf](docs/screenshots/book-scraper_detail_panel.jpg)

The full detail page is shown in [this screenshot](docs/screenshots/book-scraper_detail_full.jpg).

The Python scripts are used from the terminal, see [Setup](#setup).

## Setup

There are two ways to try this project.

### Option 1: only look at the interface

Download the repository (on GitHub: **Code → Download ZIP**, or clone it) and double-click
`book-scraper/index.html`. Nothing to install. The page reads my Supabase table, so it
only shows books while that free project is active (see the note at the top).

To try the scraper without any database: run `python scraper.py` after steps 1-2 below.
It scrapes 3 books and prints their titles and descriptions.

### Option 2: run everything with your own Supabase project

**Requirements:** Python 3 (tested with Python 3.14.3 on macOS), a browser, and a free
[Supabase](https://supabase.com) account.

1. Get the code and open the project folder:
   ```bash
   git clone https://github.com/juliavanallen19-oss/applied-programming-projects.git
   cd applied-programming-projects/book-scraper
   ```
2. Create a virtual environment and install the dependencies (versions are pinned in
   `requirements.txt`):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # on Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. In Supabase, create a new project. Open the **SQL Editor**, paste the contents of
   [`schema.sql`](schema.sql) and run it once. This creates the `books` table and makes it
   read-only for the public key (see [Security setup](#security-setup)).
4. Create your `.env` file from the template:
   ```bash
   cp .env.example .env
   ```
   Then fill in your project URL and your **publishable** key. In the Supabase dashboard,
   the project's **Connect** dialog shows both; all keys are also listed under
   **Settings > API Keys**.
   ```
   SUPABASE_URL=https://your-project.supabase.co
   SUPABASE_KEY=your-publishable-key
   ```
   `.env` is listed in `.gitignore`, so it is never committed. Never use the secret key here.
5. Scrape and save the books.

   > **`main.py` and `supabase_test.py` write to the table.** The table is read-only, so
   > they only work while two temporary write policies exist. All other scripts only read.

   First add the two write policies in the SQL Editor:
   ```sql
   create policy "anon can insert" on books for insert to anon with check (true);
   create policy "anon can update" on books for update to anon using (true) with check (true);
   ```
   Then run:
   ```bash
   python supabase_test.py   # optional: writes one test row and reads it back
   python main.py            # scrapes 50 books (about 1 minute) and saves them
   ```
   Expected output of `main.py`: `Scraped 50 books` and `Saved 50 books to Supabase`.
   Then remove the two policies again in the SQL Editor. While they exist, anyone with the
   public key can write to the table:
   ```sql
   drop policy "anon can insert" on books;
   drop policy "anon can update" on books;
   ```
   `supabase_test.py` leaves a row titled "Test Book" in the table. Delete it in your own
   project, in the Table Editor or with `delete from books where title = 'Test Book';` in
   the SQL Editor.
6. Optional: export the table and download the covers:
   ```bash
   python export_books.py      # Supabase -> books.json
   python download_covers.py   # books.json -> covers/<id>.jpg (skips existing files)
   ```
7. To make the interface show **your** table, open `index.html` in a text editor and
   replace the values of `SUPABASE_URL` and `SUPABASE_KEY` (lines 362-363) with your
   project URL and publishable key. Then open it in the browser.

## Learning

**What a database is for.** Before this project I did not really know when you would use
a database. Here the books live in a Supabase table, separate from the code: running the
scraper again updates the table without changing any file, and the scraper, the export
script and the Bookmark page all use the same data. Later I saw the same with two friends
who built an app that shows train delays: they also use Supabase. What I learned is that a
database is for data that is collected in a structured way and updated regularly, instead
of keeping it in the code and on GitHub.

**The schema.** A schema came up in class, and in my notes I only wrote
"something with a skeemer". I did not know what it meant or where it mattered. I
understood it while building: when I added category, description and cover image to the
scraper, the table needed three new columns as well, otherwise Supabase would not accept
the books. The table only takes what its columns allow, so the scraper has to turn "£51.77"
into the number 51.77 and the word "Three" into 3. That is also why the Bookmark page can
sort by price and rating. I learned that the scraper and the table are two sides that have
to agree, and that the schema is what they agree on.

**Working in one tool.** I wrote the first prompt for this project in Claude Cowork (the
desktop app), built the code with Claude Code in VS Code, and went back to Cowork with
questions. I kept copying prompts back and forth, because neither chat knew what I was
doing in the other one. That showed me that splitting the work across two tools loses the
context, and that Claude Code in VS Code can do much more than I was aware of: it does not
all have to be about code itself. Because of that, I worked fully in Claude Code in VS Code
for the TVmaze API project, with several chats there.

**A challenge and how I approached it.** Building went smoothly. The challenge came later:
Supabase emailed me that my free project would be paused because nobody used it. I looked
for ways to keep it active and found that AI could build a small automatic request that
contacts Supabase every day, so the project never counts as inactive. In class this was
called a cron job: something that runs on a schedule instead of only when you ask. I checked
in class first whether it was needed. Since it is not needed for the submission, I did not build it.
Instead this README explains what happens when the project is paused, and the screenshots
and `books.json` show the data. What I took from it is how much AI can do for me beyond
writing code: it could become my agent that keeps a service running in the background.

## Limitations and assistance

**Limitations**
- **The free Supabase project pauses** when nobody uses it for a while. The page then shows
  "The books could not be loaded". This is a limit of the free plan, not a bug, and I chose
  not to upgrade or build a workaround (see Learning). The data is still visible in the
  screenshots and in [`books.json`](books.json). To run it live, use your own free project
  ([Setup, Option 2](#option-2-run-everything-with-your-own-supabase-project)).
- **Not re-run in the final check:** I tested the project from a fresh copy.
  `main.py` and `supabase_test.py` were left out on purpose, because they write to the
  table and would need the write policies opened again. Their result is still checked: the
  live table matched the committed `books.json` exactly.
- **Option 2 was not tested from start to finish** with a brand-new Supabase project. The
  steps are based on my own project and on `schema.sql`.
- Only the first 50 of the site's 1,000 books are scraped (`MAX_BOOKS` in `main.py`).
- The scraper stops at the first page that fails to load. There is no retry.
- **Some descriptions have words glued together** (for example "RockabyeRockabye baby"),
  because the scraper joins the lines of a description without a space. The same text is in
  `books.json`. Not fixed, because it would mean scraping all 50 books again.
- Scraping only runs when you start `main.py`. Nothing updates the table automatically.
- The covers (from books.toscrape.com) and the fonts (from Google Fonts) are loaded from the
  internet, so the page needs internet.

**Assistance**
- **AI tools:** Claude Cowork (desktop app) and Claude Code in VS Code. No other AI tools.
- **Instructions:** I wrote the first prompt in Claude Cowork. The instructions I gave Claude
  Code, the task steps from class and my working rules (for example "explain in 2-3
  sentences what it does and why" before each step, and "never read, print or edit the .env
  file"), are in [`CLAUDE.md`](CLAUDE.md).
- **Code:** Claude Code wrote all the code. I ran every command myself and tested the
  results. I did not read the code myself.
- **This README and the audit:** Claude Code helped me run the audit, crop
  the screenshots and write this README. The Learning section is based on my own answers.
- **Other sources:** the data comes from books.toscrape.com. The Python libraries are
  requests, BeautifulSoup, supabase and python-dotenv. No tutorials and no external code.

## Files

| File | What it is for |
|---|---|
| `scraper.py` | Scrapes books from books.toscrape.com and returns them as dictionaries. Run alone, it scrapes 3 books as a quick test. |
| `main.py` | Runs the scraper and upserts the books into Supabase. |
| `supabase_test.py` | Writes one test row and reads it back, to check the connection and policies. |
| `export_books.py` | Reads all rows of the `books` table and writes them to `books.json`, sorted by id. |
| `books.json` | The exported copy of the table (50 books). |
| `download_covers.py` | Reads `books.json` and saves each cover to `covers/<id>.jpg`. The `covers/` folder is not in the repository. |
| `index.html` | The Bookmark interface. It reads the table live from Supabase. |
| `schema.sql` | The `books` table, row level security and the read-only policy. |
| `requirements.txt` | The Python packages, with the versions I tested. |
| `.env.example` | Template for the `.env` file (names only, no values). |
| `CLAUDE.md` | The instructions I gave Claude Code (see Assistance). |
| `docs/screenshots/` | The screenshots used in this README. |

## Table schema

The full `create table` statement and the policies are in [`schema.sql`](schema.sql).
The table has 10 columns:

| Column        | Type           | Comes from                                         |
|---------------|----------------|----------------------------------------------------|
| `id`          | bigint (PK)    | generated by the database                          |
| `title`       | text           | scraper (listing page)                             |
| `price`       | numeric(6,2)   | scraper (number, `£` removed)                      |
| `rating`      | smallint, 1-5  | scraper (star word converted to a number)          |
| `in_stock`    | boolean        | scraper                                            |
| `url`         | text, unique   | scraper (full link, used as the upsert key)        |
| `scraped_at`  | timestamptz    | set in `main.py` at scrape time                    |
| `category`    | text, nullable | scraper (breadcrumb on the detail page)            |
| `description` | text, nullable | scraper (detail page, cleaned; empty if none)      |
| `image_url`   | text, nullable | scraper (full URL of the cover image)              |

Each column name must match a key in the scraper's dictionaries, and each value must fit
the column's type. The `unique` rule on `url` is what lets the upsert recognise a book that
is already stored.

## Security setup

The `books` table has **row level security (RLS)** turned on, with **only a select
policy for the `anon` role**:

```sql
alter table books enable row level security;
create policy "anon can read" on books for select to anon using (true);
```

With RLS on, Supabase rejects every request that no policy allows. Since the only
policy allows `select`, the public (publishable) key can **read** the books but
**cannot insert, update or delete** anything. That is why it is safe for `index.html`
to contain the publishable key in plain text: anyone who opens the page's source can
see it, but all they can do with it is read data that the page already shows.

Never put a secret (`service_role`) key in `index.html` or in the repository. That key
ignores RLS and could change or delete the table.

To re-scrape, the two temporary write policies are needed: see [Setup, step 5](#option-2-run-everything-with-your-own-supabase-project).
