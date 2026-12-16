# Audit: Books to Scrape (Bookmark)

This file records the publication audit of this folder: how the audits were run, what was
checked, which issues were found, what I fixed and what is still limited. It contains no
secrets or private details.

## How the audits were run

I ran the course's audit prompt twice with Claude Code (model Claude Opus 5.5) in VS Code,
each time **from this project's folder** (`book-scraper/`), on the local repository before it
was published:

| Run | Date | Result |
|---|---|---|
| Audit #1 | 14 Dec 2026 | 18 findings |
| Audit #2 | 16 Dec 2026 | 15 findings (most repeat audit #1; 3 new) |

The audit only reads files and git data. It does not run the code and cannot see the
Supabase database, so I tested those separately (see [Functional check](#functional-check)
and [Database access rules](#database-access-rules)).

<details>
<summary>The audit prompt (used word for word)</summary>

```
Audit this project for publication in a public GitHub repository.

Inspect project files, Git status, and tracked files where available.
Check for:
- Secrets, credentials, and personal or sensitive data.
- Files that should be excluded, including local configuration, caches,
  dependency folders, and generated files.
- Missing or unsuitable .gitignore rules.
- Missing dependencies, setup instructions, or configuration examples.
- A README covering purpose, data collection, persistence, user interaction,
  setup, learning, and limitations.

Do not print secret values, modify files, execute project code, commit,
or push.

Report:
1. Issues to resolve before publishing, with file locations.
2. Recommended improvements.
3. Steps to resolve each issue.
4. Anything you could not verify.

Distinguish confirmed issues from possible concerns. Finding no issues
does not prove the project is safe.
```
</details>

## What was checked

- All files in the folder, tracked and untracked, `git status` and the full git history of
  the folder (including the commits from the original book-scraper repository).
- Secrets: the `.env` file (with my Supabase settings) is ignored and was never committed, in
  this repository or in the original one. The audit did not open it, on purpose. No secret
  key appears in any file or commit. `index.html` contains the Supabase project URL and the
  **publishable** key (see [Database access rules](#database-access-rules)).
- Commit metadata (author and committer email addresses).
- Exclusions: `.env`, `.venv/`, `__pycache__/`, the generated `covers/` folder.
- Dependencies (`requirements.txt`) and the setup instructions, including `.env.example`.
- The screenshots, including their hidden image data.
- The README against the sections the brief asks for.

## How I reviewed the findings

After each audit I went through every finding with Claude Code, one per row, and decided:
**action required**, **optional improvement** or **no action**, with a reason for each.

- **Audit #1 (18 findings):** 6 action required, 5 optional improvements (all done),
  7 no action.
- **Audit #2 (15 findings):** 4 action required (this AUDIT.md, the clone URL in the README,
  the check after publishing, and checking that the original repository is private, already
  done), 1 optional improvement, 10 no action. I also checked every action-required and
  optional row of audit #1 against audit #2: 10 of 11 were resolved, 1 partly (the clone URL
  placeholder, which needed the real repository and is now fixed).

## Issues found and fixes made

| Issue (audit) | Fix | Commit |
|---|---|---|
| README was missing Learning, Limitations and assistance, a screenshot and a Purpose heading (#1) | Rebuilt the README with all sections from the brief, two setup options, and a link to `CLAUDE.md` (the instructions I gave Claude Code) | `be65436` |
| Screenshots untracked and not in the README (#1) | Cropped, resized to 1400 px, saved as JPG (about 150 KB each), one renamed to `book-scraper_detail_panel.jpg`, embedded or linked in the README | `f0df626` |
| The page only works while my free Supabase project is active; it pauses when nobody uses it (#1) | Note box at the top of the README and a Limitations bullet. The data can still be seen in the screenshots and in `books.json`. Setup Option 2 explains how to use your own free project. I decided against an offline fallback in the page: not part of the task | `be65436` |
| The publishable key in `index.html` is only safe if the database is read-only for it (#1) | Checked the live access rules, see [Database access rules](#database-access-rules) | no file change |
| Commits showed my personal email address (#1) | Before the first push, rewrote the author/committer email of every commit in the repository to my GitHub noreply address. Checked afterwards: same number of commits, same files, messages and dates, only the email changed | whole history (15 Dec) |
| The 50 downloaded cover images (`covers/`) were committed, although the page does not use them and `download_covers.py` can recreate them (#1) | Stopped tracking `covers/` and added it to `.gitignore` | `f7b67bd` |
| Package versions not pinned (#1, optional) | `requirements.txt` pinned to the versions that worked in the functional check; README says "tested with Python 3.14.3 on macOS" | `b66b463` |
| `venv/` (without dot) not ignored (#1, optional) | Added to the root `.gitignore` | `b66b463` |
| No warning that `main.py` and `supabase_test.py` write to the database; the "Test Book" row they leave; no credit for the data source (#1, optional) | Warning box and how to delete the test row in Setup; data source line (books.toscrape.com, a demo shop for practising scraping) in Data collection | `be65436` |
| README Setup still had `<repository-url>` as a placeholder (#2) | Real clone URL of this repository | see Changes after audit #2 |
| Limitations only named the covers as needing internet, not the Google Fonts (#2, optional) | Bullet now names both | see Changes after audit #2 |

Between the two audits I also did my own style check of the README and removed build dates
and mentions of the professor from the text (`97882c7`). This was not an audit finding.

**Side effect of the email rewrite:** the first commit of the original repository
("Initial commit", `2d66046`) was signed by GitHub. Because its author email changed, it lost
its "Verified" badge. This could not be avoided and does not change its content.

## Database access rules

The page reads the books directly from Supabase with the **publishable** key in `index.html`.
This key is meant to be public. It is safe only if the table's access rules (row level
security) allow reading and nothing else. The audit cannot see the database, so I checked
the live rules myself on 15 Dec 2026 in the Supabase SQL Editor (`pg_policies` for the
`books` table). Result: exactly one rule, `anon select`, which allows `SELECT` for the public
role. There are no insert, update or delete rules, so the key can only read. I kept a
screenshot of the result.

The live rule is called `anon select`, while `schema.sql` calls it `anon can read`. It was
created under an earlier name. The effect is the same.

## Checked and left as it is (no action)

- **`CLAUDE.md` is public:** it holds the instructions I gave Claude Code. I read it in full:
  no secrets and no personal details, so nothing needed to be removed. It stays as the
  original record of how I worked and is linked from the README.
- **Old cover images in the history:** `covers/` was removed from tracking in `f7b67bd`, but
  older commits still contain the images. I chose not to rewrite the history for this: they
  are small public covers from a demo site, with no personal data.
- **Python version:** the README states the version I tested (3.14.3), not a minimum, because
  I never tested an older version.
- **Book ids run from 3 to 72, not 1 to 50:** rows from earlier test runs were deleted, and the
  database does not reuse ids. Normal behaviour.
- **Screenshot metadata:** checked; only image size, resolution, colour profile and the macOS
  "Screenshot" label. No location, device or name.
- **Original repository:** checked read-only on 15 Dec 2026 (same commits as imported, no
  `.env` ever committed, no secret key in its history). On 16 Dec 2026 it was private with
  0 forks, and it stays private.

## Functional check

The audit does not run code, so I tested the project separately on 14 Dec 2026 from a fresh
clone: a new virtual environment, `pip install -r requirements.txt`, `scraper.py` (3 books),
`export_books.py` (the output was byte-identical to the committed `books.json`),
`download_covers.py`, and `index.html` in Chrome (covers, search, category filter, sorting,
grid/list, detail panel and page, favourites and read lists after a reload). All worked.

`main.py` and `supabase_test.py` were **not** re-run on purpose: they write to the table and
would need the write rules opened again. Their result is still checked: the live table
matched the committed `books.json` exactly.

## Changes after audit #2

After audit #2 only documentation changed: the clone URL and the Google Fonts bullet in the
README, the root README and this AUDIT.md. I checked them with a diff review and a search for
keys, email addresses and local paths, so I did not run a third audit.

One more change came later: in a separate review after audit #2 I found that some book
descriptions have words glued together (for example "RockabyeRockabye baby"), because the
scraper joins lines without a space. I added this to the README Limitations (`e6de862`).
Documentation only, no code change, checked with a diff review.

## Remaining limitations

- The free Supabase project pauses when nobody uses it. The page then shows "The books could
  not be loaded". The screenshots and `books.json` show the data.
- Setup Option 2 (with a brand-new Supabase project) was not tested from start to finish.
- `main.py` and `supabase_test.py` were not re-run in the final check (see above).
- The page needs internet for the covers and the fonts.
- Some book descriptions have words glued together (scraper limitation, also in `books.json`);
  not fixed, because it would mean scraping again.
- The automated audit cannot see the database and cannot prove the project is safe; it only
  reports what it found.

## Checks after publishing

On 16 Dec 2026, after the push, I checked the public repository the way a visitor sees it.
I did the private-window check myself. Claude Code ran the other checks without a GitHub
login, in a temporary folder outside the project, and deleted the folder afterwards.

- **Logged out:** in a private browser window the root README, this folder, the README with
  all three screenshots and this AUDIT.md all showed correctly. All links and images in the READMEs
  and AUDIT.md files were also checked without a login: 49 checked, none broken.
- **Commit emails:** all 46 commits on GitHub show my GitHub noreply address. The 3 commits
  GitHub made on its website show GitHub's own address. No personal email.
- **Download ZIP:** the ZIP contains exactly the tracked files (no `.env`, no `covers/`).
  Opened from the ZIP, `index.html` loaded all 50 books with covers, because the Supabase project
  was active that day. The free project pauses when it is not used for a while (see the note at
  the top of the README), so on another day the page can show "could not be loaded" instead.
- **Fresh copy:** in a new clone of the public repository: new virtual environment,
  `pip install -r requirements.txt` installed the pinned versions, `python scraper.py` printed
  the first books and `python download_covers.py` reported "50 downloaded, 0 already existed,
  0 failed or skipped". Afterwards `git status` was clean, so `.venv/` and `covers/` are ignored
  as they should be. `main.py` and `supabase_test.py` were not run on purpose, because they write
  to the database.
- **Limitation:** setup Option 2 with a brand-new Supabase project is still not tested end to
  end (see [Remaining limitations](#remaining-limitations)).
