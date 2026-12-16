# Momentum Focus (V1)

![New tab with my own background photo, the time, the greeting and today's focus](docs/screenshots/momentum_newtab.jpg)

## Purpose

Momentum Focus is a Chrome extension that replaces the new-tab page. Every new tab shows the time with a greeting, one main focus for today, and your own background picture.

I built it for the class on 30 Sep 2026. The task was to look at the Momentum extension, pick 3-5 features of our own, write a PM-doc with acceptance criteria, and then build a first version (V1) from it.

I kept it to three features on purpose. The page should not distract while working or studying, but a personal picture and sentence might give someone a smile when they open a new tab. White noise, quotes, weather, a to-do list, a settings page and multiple backgrounds are out of scope for V1.

V1 was built from [PM-doc.md](PM-doc.md): 3 features and 16 acceptance criteria (A1-C6). Each criterion has a code: the letter is the feature (A clock and greeting, B background, C daily focus) and the number counts the criteria, so C5 means "the focus is cleared on a new day". All 16 passed when tested by hand in Chrome (see the [test checklist](#manual-test-checklist) below).

## Data collection

Not applicable. The extension does not collect data from anywhere. It calls no API, makes no network requests and has no tracking. The only data it uses is what you give it yourself: the focus sentence you type and the image you drop onto the page. You can check this in `manifest.json`: it only asks for the `storage` and `unlimitedStorage` permissions and has no permission to access any website.

## Data persistence

The extension saves two things in `chrome.storage.local`, Chrome's own storage space for this extension. It stays on your computer: there is no account and no server.

| Key | What is stored | Why |
|---|---|---|
| `background` | the image you dropped, saved as a data URL (the image turned into one long text string) | so the background is still there after closing the tab or restarting Chrome |
| `focus` | your focus text and the date you saved it, e.g. `{ text: "Finish the essay", date: "2026-12-15" }` | so the focus stays for the rest of the day, and the date lets the page ignore a focus from an earlier day |

The extension also asks for `unlimitedStorage`, because large photos saved as data URLs can go over Chrome's default limit of about 10 MB.

An old focus is not deleted at midnight. It is simply not shown once its date is no longer today, and the next focus you save replaces it. To delete all saved data, remove the extension on `chrome://extensions`.

## User interaction

Open a new tab. You see the time (24-hour), a greeting that changes with the time of day, and the question "What is your main focus today?". The cursor is already in the input field.

![First view: default background and the focus question](docs/screenshots/momentum_empty.jpg)

- **Set your focus:** type one sentence and press Enter. It is shown under "Today" on every new tab for the rest of the day. If you press Enter without typing anything, nothing is saved and the question stays.
- **Change or remove it:** click the focus text, edit it and press Enter. To remove it, delete all the text and press Enter: the question comes back.
- **Set a background:** drag an image (for example a JPG or PNG) from your computer anywhere onto the page. While you drag, the page gets darker with a dashed border. Drop one image: if you drop several files, only the first one is used. Files that are not images are ignored.
- **Change the background:** just drop a new image. It replaces the old one.
- **The next day** the question comes back, and you can set a new focus. Your background stays the same on every day until you drop a new image.

## Setup

**Requirements:** Google Chrome on a computer. The extension uses Manifest V3. I tested it in Chrome on macOS. Other Chromium browsers (Edge, Brave) should work but were not tested. Firefox and Safari are not supported.

**Dependencies and configuration:** Not applicable. The extension is plain HTML, CSS and JavaScript: there is nothing to install, no build step, and no API keys or settings.

1. Download this repository: on GitHub click **Code → Download ZIP** and unzip it, or clone it with git.
2. In Chrome, open `chrome://extensions`.
3. Turn on **Developer mode** (top right).
4. Click **Load unpacked** and choose the `momentum` folder, the one that contains `manifest.json`. Choosing the main repository folder does not work.
5. Open a new tab. The first time, Chrome may show a bar asking "Change back to Google?". Click **Keep it**, otherwise Chrome goes back to its normal new tab.

If you already have another extension that replaces the new tab (for example the real Momentum), switch it off on `chrome://extensions` first. Chrome only uses one of them.

After changing the code, click the reload icon on the extension card and open a new tab.

## Learning

**What I learned.** As a structured person, I usually start with a plan, but my plans are mostly lists of steps: first this, then that. For the PM-doc in class I wrote down what the result has to do before anything existed. With sentences like "C6: An empty input is not saved." I had a clear idea of the final goal, and at the end I tested V1 by going through them one by one. That is the difference I learned: a list of steps tells me what to do next, but acceptance criteria tell me when I am really done.

Working with Claude Code was not new to me. I had already built an online version of the game Hitster with it in my Introduction to Programming course. What impressed me here was how much a clear description helps: from the task and the PM-doc, Claude Code built a first V1 that already worked. For my other two projects in this course (Books to Scrape and TVmaze API) I did not write a PM-doc. A list of steps was enough there.

**A challenge and how I approached it.** Nothing broke while building, so my challenge was testing. How do I check that the focus disappears on a new day (C5) without waiting a day? Claude's idea was to write a focus with yesterday's date into the extension's storage. I typed the command into the Chrome console, and the page ignored the old focus, as it should. The greeting times (A4) were tested the same way, with fake hours instead of waiting until 5 in the morning. I found it super nice and interesting to see how an engineer can test a product without another computer or endless time.

**Seeing the theory later.** A few weeks after this class, my Product Management course covered user stories. A user story describes what a user wants, and it ends with acceptance criteria that say when the story is done. When we read about it, I recognised my own PM-doc. Feature B says "the user drops an image and it becomes the background", and B4 says when that is done: "The chosen image is still the background after closing and reopening the tab or the browser." So the small PM-doc from class is what product teams really use to agree on when something is done.

## Limitations and assistance

**Limitations of V1**
- There is no button to remove the background image. You can only replace it with a new one, or delete all saved data by removing the extension.
- Saving is not checked: if Chrome fails to save the image or the focus, the page does not tell you.
- The daily reset happens when a tab is opened: a tab left open past midnight shows yesterday's focus until it is reloaded.
- It only works in Chrome (see Setup), and it is not in the Chrome Web Store, so it has to be loaded with "Load unpacked".

**Assistance**
- **AI tool:** Claude Code (desktop app). No other AI tools.
- **PM-doc:** I explained the class task to Claude Code. It told me how it understood the task and how it would write the PM-doc. I chose the three features, then read and confirmed the PM-doc.
- **Code:** Claude Code wrote all the code of V1 (the commit "Building V1" is marked as co-authored by Claude). I did not read the code myself.
- **Testing:** Claude ran the checks it could do. I did the ones that needed a person in Chrome. The console commands for the two time tests (greeting times and new day) came from Claude, and I typed them in.
- **This README and the audit:** Claude Code helped me run the audit, crop the screenshots and write this README. The Learning section is based on my own answers.
- **Other sources:** I looked at the real Momentum extension to understand the task, not to see how to build it. No tutorials and no external code.

## Manual test checklist

Each line is one acceptance criterion from [PM-doc.md](PM-doc.md). All 16 passed when tested by hand in Chrome from a fresh copy of this repository.

**A. Clock + greeting**
- [x] New tab shows this page (A1)
- [x] Time is `HH:MM`, 24-hour (A2) and changes on its own (A3)
- [x] Greeting matches the hour (A4)

**B. Background**
- [x] Default gradient with no image (B1)
- [x] Drop a JPG/PNG: it becomes the background (B2), fills the screen (B3)
- [x] Still there after closing the tab / restarting Chrome (B4)
- [x] Dropping a non-image changes nothing (B5)
- [x] Text is readable on top of the image (B6)

**C. Daily focus**
- [x] Prompt and input show when nothing is saved (C1)
- [x] Enter saves and shows the text (C2)
- [x] Still there after reopening (C3)
- [x] Click the text to edit it (C4)
- [x] Next day the prompt is back (C5)
- [x] Empty input is not saved (C6)
