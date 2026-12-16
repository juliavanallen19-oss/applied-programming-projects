# Audit: Showfinder (TVmaze API)

This file records the publication audit of this folder: how the audits were run, what was
checked, which issues were found, what I fixed and what is still limited. It contains no
secrets or private details.

## How the audits were run

I ran the course's audit prompt twice with Claude Code (model Claude Opus 5.5) in VS Code,
each time **from this project's folder** (`tvmaze-api/`), on the local repository before it
was published:

| Run | Date | Result |
|---|---|---|
| Audit #1 | 14 Dec 2026 | 26 findings |
| Audit #2 | 16 Dec 2026 | 16 findings (10 repeats of audit #1, 6 new) |

The audit only reads files and git data. It does not run the code, so I tested the app
separately (see [Functional check](#functional-check)).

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
  the folder (including the step-by-step commits from the original TvMaze-API repository).
- Secrets: TVmaze is an open API, so there is no API key, no `.env` file and no password
  anywhere.
- Personal data in files and in the history: a local folder path with my username in the old
  README, and a personal description in the old `CLAUDE.md`.
- Commit metadata (author and committer email addresses).
- Exclusions: `.venv/`, `__pycache__/`, `.env`, `.DS_Store`.
- Dependencies (`requirements.txt`, pinned), the minimum Python version and the setup
  instructions for Mac and Windows.
- The screenshots, including their hidden image data, and the TVmaze terms.
- The code's error handling (read only, not run), and the README against the sections the
  brief asks for.

## How I reviewed the findings

After each audit I went through every finding with Claude Code, one per row, and decided:
**action required**, **optional improvement** or **no action**, with a reason for each.

- **Audit #1 (26 findings):** 13 action required, 5 optional improvements (all done),
  8 no action. One correction to the audit: the minimum Python version is 3.10, not 3.9 (I
  checked the pinned packages).
- **Audit #2 (16 findings):** 2 action required (the root README, and checking that the
  original repository is private, which it is), 2 optional improvements (Windows lines in
  the README, the TVmaze rules for images), 12 no action. Two corrections to the audit: one
  line it named in `main.py` does not format numbers the way it described, and its public
  Wi-Fi example was too broad (see below). I also checked every action-required and optional row of audit #1
  against audit #2: 16 of 18 were resolved, 2 partly (the Windows lines and the root README
  line), both now fixed.

## Issues found and fixes made

| Issue (audit) | Fix | Commit |
|---|---|---|
| The README had an absolute local folder path with my username (#1) | Removed; Setup now starts with "open the `tvmaze-api` folder" | `72ce107` |
| README was missing Data collection, Data persistence, User interaction, Learning, Limitations and assistance; two different setup sections; no Windows commands; no configuration and Python version notes (#1) | Rebuilt the README with all sections from the brief: one Setup section (Mac and Windows), "Configuration: Not applicable" (no key), Python 3.10 or newer, the "Address already in use" tip, the title "Showfinder", and the TVmaze rules I checked on the API page | `72ce107` |
| Screenshots untracked, large and not in the README (#1) | Cropped, resized to 1400 px, saved as JPG (from 4.9 MB to 0.8 MB in total), all four embedded in the README | `db66eab` |
| `CLAUDE.md` (the instructions I gave Claude Code) described me personally (#1) | Replaced the personal block with a neutral line ("The student directs and tests; Claude Code writes and runs the code"); task and working rules kept | `44cc53a` |
| The terminal version (`main.py`) ended on any API error, e.g. no internet (#1, optional) | Error handling moved inside the menu loop: a message appears and the menu comes back. Re-tested with no internet and an unknown country code | `d2deb9c` |
| Commits showed my personal email address (#1) | Before the first push, rewrote the author/committer email of every commit in the repository to my GitHub noreply address. Checked afterwards: same number of commits, same files, messages and dates, only the email changed | whole history (15 Dec) |
| Unclear error for an unknown country code (#1, optional) | Disclosed in Limitations, no code change | `72ce107` |
| Windows block had no `python main.py`; "Terminal window" was Mac wording (#2, optional) | Added the line; now "Terminal (Mac) or Command Prompt (Windows) window" | see Changes after audit #2 |
| Screenshots show TV posters; their licence was not checked (#2, optional) | Read TVmaze's rules, see [TVmaze rules and posters](#tvmaze-rules-and-posters) | no file change |
| Root README was a placeholder and did not name Showfinder (#2, repository level) | Root README written with the line "TVmaze API: Showfinder" | see [root README](../README.md) |

Between the two audits I also did my own style check of the README and removed build dates
and mentions of the professor from the text (`013e1e2`). This was not an audit finding.

**Side effect of the email rewrite:** the first commit of the original repository
("Initial commit", `225ff26`) was signed by GitHub. Because its author email changed, it lost
its "Verified" badge. This could not be avoided and does not change its content.

## TVmaze rules and posters

I read the official API page (tvmaze.com/api): the data is licensed CC BY-SA 4.0 and may be
used as long as TVmaze is credited, which Showfinder does in the page footer, in the terminal
version and in the README. Showfinder waits and tries again when TVmaze answers "too many
requests" (429), as the page asks.

The screenshots show TV posters loaded from TVmaze. I read TVmaze's API page, Terms of Service
and Copyright Policy: the data is CC BY-SA 4.0 and linking directly to the images is allowed,
but none of the pages say who owns the posters or whether screenshots are allowed. The posters
belong to the networks/studios. They are only used here to show how the app works in this
non-commercial coursework.

## Checked and left as it is (no action)

- **Old local path in the history:** older commits still contain a local folder path with my
  username (last in `d2deb9c`, removed in `72ce107`). I removed it from the README and did not
  rewrite the history: it reveals nothing beyond my GitHub username, and rewriting file
  contents would change the step-by-step history.
- **Old `CLAUDE.md` in the history:** the file was cleaned in `44cc53a`; older commits keep
  the earlier version with a short personal description. Not rewritten, for the same reason.
- **Episode or season without a number (terminal version):** an episode or season without a
  number would stop the program. This is unlikely: the episode list leaves out specials (the
  only episodes without a number), and the schedule already handles a missing episode number.
  It never happened in testing. Not fixed in V1; noted for the next version.
- **An answer that is not JSON:** if TVmaze ever answered with something that is not JSON,
  `tvmaze.py` would not catch it (the web app shows a technical message, the terminal version
  stops). This is unlikely: all requests use https, and TVmaze's error answers are already
  handled. It never happened in testing. Not fixed in V1; noted for the next version.
- **`.DS_Store`:** ignored by the root `.gitignore` of the repository (checked with
  `git check-ignore`); the project `.gitignore` covers the Python files (`.venv`,
  `__pycache__`, `.env`).
- **"Top rated on TV today" is US only:** a design choice, shown on screen as "(US)"; other
  countries are in the TV schedule.
- **No LICENSE file:** on purpose; the root README says this is coursework.
- **Original repository:** checked on 16 Dec 2026: private, 0 forks. It stays private, because
  its history still has the old path, the old `CLAUDE.md` and the old email address.

## Functional check

The audit does not run code, so I tested the app separately on 14 Dec 2026 from a fresh
clone: `start.command` (also by double-click in Finder), the web app with all 8 TVmaze
endpoints, every option of the terminal version `main.py`, and the error cases (unknown show,
empty name, wrong episode, wrong date, no internet, unknown country code). Everything worked
except two points: `main.py` ended on an API error (fixed in `d2deb9c`) and the unclear
message for an unknown country code (in Limitations). After the fix I re-tested `main.py`
with no internet and an unknown country code: the message appears and the menu comes back.

## Changes after audit #2

After audit #2 only documentation changed: the Windows lines in the README, the root README
and this AUDIT.md. I checked them with a diff review and a search for keys, email addresses
and local paths, so I did not run a third audit.

## Remaining limitations

- The terminal version's number menus are not intuitive; the web app is the main way to use
  Showfinder.
- Suggestions appear with a short delay.
- An unknown country code gives only a general error message (422).
- Searching by episode name is not possible.
- In the terminal version, an error inside a show's menu goes back to the main menu.
- Showfinder does not send its own User-Agent (recommended by TVmaze, not required).
- Tested on macOS only; `start.bat` (Windows) not tested. The 429 retry was only checked by
  reading the code, because it cannot be triggered safely.
- The automated audit cannot prove the project is safe; it only reports what it found.

## Checks after publishing

On 16 Dec 2026, after the push, I checked the public repository the way a visitor sees it.
I did the browser and Finder checks myself. Claude Code ran the other checks without a GitHub
login, in a temporary folder outside the project, and deleted the folder afterwards.

- **Logged out:** in a private browser window the root README, this folder, the README with all
  four screenshots and this AUDIT.md all showed correctly. All links and images in the READMEs and
  AUDIT.md files were also checked without a login: 49 checked, none broken.
- **Commit emails and branches:** all 46 commits on GitHub show my GitHub noreply address. The 3
  commits GitHub made on its website show GitHub's own address. GitHub has only the `main` branch
  (branches page and `git ls-remote origin`).
- **Download ZIP and `start.command` (macOS 26):** I downloaded the ZIP in the browser and
  double-clicked `start.command`. macOS said "start.command" Not Opened ("Apple could not verify
  ... is free of malware"), with only Move to Trash and Done. Right-click, Open showed the same
  message, so the tip in the README no longer worked. It only opened after System Settings,
  Privacy & Security, **Open Anyway**, and one more **Open Anyway** in the next message. Then
  Terminal set everything up (about 30 seconds) and Showfinder opened in the browser.
  **Fix:** I replaced the tip in Setup step 2 of the README with these steps, in the same commit
  as this section. The `bash start.command` route in Terminal is still there as an alternative.
- **Fresh copy:** in a new clone of the public repository, `pip install -r requirements.txt`
  installed exactly the listed versions. The web app loaded its start page and all 8 of its API
  routes answered. In `main.py`, search, episodes, cast, seasons, one episode and the schedule
  worked. A wrong country code showed the error message and went back to the menu.
- **Limitations:** the macOS warning will appear for every visitor the first time, because the
  file is not signed by Apple. Windows (`start.bat`) is still not tested.
