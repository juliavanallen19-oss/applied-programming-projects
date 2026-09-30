# Momentum Focus (V1)

A Chrome extension that replaces the new-tab page with a clock, a greeting, your daily focus and your own background image. Built from [PM-doc.md](PM-doc.md).

## Install (unpacked)
1. Open `chrome://extensions`
2. Turn on **Developer mode** (top right)
3. Click **Load unpacked** and choose this folder
4. Open a new tab

After changing code, click the reload icon on the extension card and open a fresh tab.

## Manual test checklist
**A. Clock + greeting**
- [ ] New tab shows this page (A1)
- [ ] Time is `HH:MM`, 24-hour (A2) and changes on its own (A3)
- [ ] Greeting matches the hour (A4)

**B. Background**
- [ ] Default gradient with no image (B1)
- [ ] Drop a JPG/PNG: it becomes the background (B2), fills the screen (B3)
- [ ] Still there after closing the tab / restarting Chrome (B4)
- [ ] Dropping a non-image changes nothing (B5)
- [ ] Text is readable on top of the image (B6)

**C. Daily focus**
- [ ] Prompt and input show when nothing is saved (C1)
- [ ] Enter saves and shows the text (C2)
- [ ] Still there after reopening (C3)
- [ ] Click the text to edit it (C4)
- [ ] Next day the prompt is back (C5)
- [ ] Empty input is not saved (C6)
