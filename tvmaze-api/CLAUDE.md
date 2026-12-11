# Project context

## Who
- Julia, Master's student, **no programming background**, not a native English speaker.
- Graded course task (Applied Programming).

## Task
Small Python program on the open TVmaze API (https://www.tvmaze.com/api, no API key).
- **Core feature:** user types a show name (e.g. "Big Bang Theory"), presses Enter, gets the episode list.
  - `GET /singlesearch/shows?q=NAME` -> show id (66 for Big Bang Theory)
  - `GET /shows/{id}/episodes` -> episodes
- **Then extend** with 2-3 features using other endpoints (cast, seasons, episode by number, schedule).
- **Error handling:** 404, 429 (rate limit).
- **Credit TVmaze** in the program (data is CC BY-SA 4.0).

## Main goal
Julia must truly **understand the API system**: endpoint names, why IDs are used instead of names, what else can be built on it.

## How to work (rules for Claude)
- Work **step by step**; explain each step in **simple English, concise bullets**.
- Claude writes and runs all code; Julia does not edit code.
- ~~Quiz questions after each step~~ — Julia asked to stop them (2026-11-18). Do NOT ask check questions.
- **Commit to git after each step** with a clear message.
- Tech: Python, `requests` library, virtual environment in `.venv` (not committed).
- Keep it simple and get done fast.
