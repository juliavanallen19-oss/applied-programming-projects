# Audit: Momentum Focus (V1)

This file records the publication audit of this folder: how the audits were run, what was
checked, which issues were found, what I fixed and what is still limited. It contains no
secrets or private details.

## How the audits were run

I ran the course's audit prompt twice with Claude Code (model Claude Opus 5.5) in VS Code,
each time **from this project's folder** (`momentum/`), on the local repository before it was
published:

| Run | Date | Result |
|---|---|---|
| Audit #1 | 14 Dec 2026 | 26 findings |
| Audit #2 | 16 Dec 2026 | 12 findings (10 repeats of audit #1, 2 new) |

The audit only reads files and git data. It does not run the code, so I tested the
extension separately (see [Functional check](#functional-check)).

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
  the folder (including the 4 commits from the original momentum repository).
- Secrets and personal data: none of the files contain keys or passwords. The extension
  has no API, no network access and no host permissions in `manifest.json`.
- Commit metadata (author and committer email addresses).
- The screenshots, including their hidden image data (Exif).
- Exclusions: `.DS_Store` files and whether a `.gitignore` is needed.
- The README against the sections the brief asks for, and the setup instructions.

## How I reviewed the findings

After each audit I went through every finding with Claude Code, one per row, and decided:
**action required**, **optional improvement** or **no action**, with a reason for each.

- **Audit #1 (26 findings):** 10 action required, 7 optional improvements (all done),
  9 no action.
- **Audit #2 (12 findings):** 2 action required (both for the whole repository: the root
  README and publishing), 1 optional improvement, 9 no action. I also checked every
  action-required and optional row of audit #1 against audit #2: 16 of 17 were resolved, the
  last one (a coursework/licence line) was planned for the root README and is now done.

## Issues found and fixes made

| Issue (audit) | Fix | Commit |
|---|---|---|
| README was missing most sections the brief asks for: Data collection, Data persistence, Learning, Limitations and assistance; Purpose and User interaction were too thin (#1) | Rebuilt the README with all sections; "Not applicable" + reason for Data collection; Setup with requirements and the exact folder to load | `0233333` |
| No screenshot in the README; the screenshot files were untracked, very large and showed Chrome's bottom bar (#1) | Cropped, resized to 1400 px, saved as JPG (118 KB and 51 KB), added and embedded in the README | `aed7e7e` |
| Commits showed my personal email address (#1) | Before the first push, rewrote the author/committer email of every commit in the repository to my GitHub noreply address. Checked afterwards: same number of commits, same files, messages and dates, only the email changed | whole history (15 Dec) |
| `unlimitedStorage` permission not explained; saving has no error message; only the first of several dropped images is used; the daily reset only happens when a tab is opened; not tested in other browsers (#1, optional) | Explained in the README (Data persistence, User interaction, Limitations, Setup). No code change. Three ideas added to the PM-doc under "Later (not V1)": an error message when saving fails, resetting the focus at midnight in open tabs, an own icon | `0233333`, `19cc1c3` |
| PM-doc not clearly linked as the spec (#1, optional) | Purpose now says V1 was built from `PM-doc.md` (3 features, 16 acceptance criteria); all 16 checklist boxes ticked | `0233333` |
| No root README, no coursework/licence line, no "not affiliated" note (#1 and #2, repository level) | Root README written: links to all three projects, coursework/no-licence line, "not affiliated with Momentum" | see [root README](../README.md) |

Between the two audits I also did my own style check of the README and removed build dates
from the text (`a85f53e`). This was not an audit finding.

**Side effect of the email rewrite:** the merge commit of pull request #1 (`2043353`) was
signed by GitHub. Because its author email changed, it lost its "Verified" badge. This
could not be avoided and does not change its content.

## Checked and left as it is (no action)

- **`newfile.md` in the history:** a small git exercise file created in class (first name
  only). It was removed in `f344197`. I could have removed it from the history too, but chose
  not to: it reveals nothing private, since my first name is already part of my GitHub
  username.
- **Background photo in the screenshot:** my own photo of a public place, no people, no
  location data in the file (the Exif data only says "Screenshot" plus a colour profile).
  Kept on purpose.
- **No `.gitignore` inside `momentum/`:** not needed. The root `.gitignore` covers this folder
  (`.DS_Store`), and the extension has no dependencies, secrets or generated files.
- **Clearing the focus gives "no feedback":** after clearing, the page shows the empty
  question, which is the normal "no focus yet" state. Tested under criterion C4.
- **C5 says the focus is "cleared":** technically an old focus is only hidden once its date
  is not today, and replaced by the next one. From the user's side this meets C5, and the
  README explains the storage. The PM-doc was not changed after the build.
- **No own extension icon:** cosmetic, only visible on `chrome://extensions`. Listed in the
  PM-doc under "Later".
- **Original repository:** checked read-only. Same 4 commits as imported, branch
  `building-v1` merged into `main`, no stashes. On 16 Dec 2026 it was still private with
  0 forks, and it stays private.

## Functional check

The audit does not run code, so I tested the extension separately on 14 Dec 2026: I loaded
`momentum/` from a fresh clone in Chrome (Load unpacked) and checked all 16 acceptance
criteria from the PM-doc by hand. All 16 passed. The greeting boundaries (A4) were checked
in the DevTools console, and the daily reset (C5) by saving a focus with yesterday's date.
Since then only the README, the PM-doc and the screenshots changed, not the code
(`manifest.json`, `newtab.html`, `script.js`, `style.css` are unchanged).

## Changes after audit #2

Nothing inside `momentum/` changed after audit #2. The only follow-up was at repository
level: the root README and this AUDIT.md. These are documentation only. I checked them with a
diff review and a search for keys, email addresses and local paths, so I did not run a third
audit.

## Remaining limitations

- Tested in Chrome on macOS only. Other Chromium browsers (Edge, Brave) were not tested;
  Firefox and Safari are not supported.
- Saving is not checked: if Chrome fails to save the image or the focus, the page does not
  say so.
- A tab left open past midnight shows yesterday's focus until it is reloaded.
- No button to remove the background image.
- The automated audit cannot prove the project is safe; it only reports what it found.

## Checks after publishing

On 16 Dec 2026, after the push, I checked the public repository the way a visitor sees it.
I did the browser checks myself. Claude Code ran the other checks without a GitHub login,
in a temporary folder outside the project.

- **Logged out:** in a private browser window the root README, this folder, the README with
  both screenshots and this AUDIT.md all showed correctly. All links and images in the READMEs
  and AUDIT.md files were also checked without a login: 49 checked, none broken.
- **Commit emails:** all 46 commits on GitHub show my GitHub noreply address. The 3 commits
  GitHub made on its website show GitHub's own address. No personal email.
- **Download ZIP:** I downloaded the ZIP in the browser, switched off my own copy of the
  extension, loaded `momentum/` from the ZIP with Load unpacked and opened a new tab (Chrome 159,
  macOS 26). The time, "Good evening" and the focus question showed correctly.
- **Limitation:** this was one quick check of the new tab, not a repeat of all 16 acceptance
  criteria. The code has not changed since those were tested (see [Functional check](#functional-check)).
