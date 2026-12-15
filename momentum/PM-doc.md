# PM-Doc: Momentum-style New Tab Extension (V1)

## 1. What are we building?

A **Chrome extension** that replaces the new-tab page with a calm, personal study-focus page.

Every time the user opens a new tab, they see:
- the **time and a greeting**
- their **daily focus** (one main goal for today)
- their **own background image**

Everything is stored locally in the browser. There is no account, no server, and no internet needed.

**Out of scope for V1:** white noise, quotes, weather, to-do list, settings page, multiple backgrounds.

## 2. Features and acceptance criteria

### Feature A: Clock + greeting

Shows the current time and a greeting that matches the time of day.

| # | Acceptance criterion |
|---|---|
| A1 | Opening a new tab shows the extension page instead of the default Chrome new tab. |
| A2 | The current time is shown in `HH:MM` (24-hour) format. |
| A3 | The time updates automatically without reloading the page. |
| A4 | The greeting is "Good morning" from 05:00 to 11:59, "Good afternoon" from 12:00 to 17:59, and "Good evening" from 18:00 to 04:59. |

### Feature B: Custom background (drag & drop)

The user drops an image onto the page and it becomes the background.

| # | Acceptance criterion |
|---|---|
| B1 | The page has a default background (a solid color or gradient) when no image has been chosen. |
| B2 | Dragging an image file onto the page and dropping it sets it as the full-screen background. |
| B3 | The background image covers the whole screen without stretching (cropped to fit). |
| B4 | The chosen image is still the background after closing and reopening the tab or the browser. |
| B5 | Dropping a file that is not an image is ignored, and the current background stays unchanged. |
| B6 | Text (time, greeting, focus) stays readable on top of the image (for example, with a dark overlay). |

### Feature C: Daily focus

The user writes one main goal for today, and it is saved.

| # | Acceptance criterion |
|---|---|
| C1 | If no focus is set, the page shows the question "What is your main focus today?" with an input field. |
| C2 | Pressing Enter saves the focus and shows it as text in place of the input. |
| C3 | The saved focus is still shown after closing and reopening the tab or the browser on the same day. |
| C4 | The user can edit or clear the focus after saving it (for example, by clicking it). |
| C5 | On a new calendar day, the saved focus is cleared and the question is shown again. |
| C6 | An empty input is not saved. |

## 3. Technical notes (kept simple)

- Chrome Extension, **Manifest V3**.
- Overrides the new tab page (`chrome_url_overrides`).
- Plain **HTML + CSS + JavaScript**, no frameworks and no build step.
- Storage: `chrome.storage.local`. It holds the background image (as a data URL) and the focus text with its date.
- Planned files: `manifest.json`, `newtab.html`, `style.css`, `script.js`.

## 4. Definition of done for V1

- All acceptance criteria above pass when tested by hand in Chrome.
- The extension loads without errors through "Load unpacked" in `chrome://extensions`.

## 5. Later (not V1)

White noise, quote of the day, weather, and a settings page. Each one starts again from a new PM-doc section.

Small improvements found in the audit (Dec 2026):
- Show an error message when saving the image or the focus fails.
- Reset the focus at midnight also in tabs that are already open.
- An own extension icon.
