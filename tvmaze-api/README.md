# Showfinder: TVmaze API project

![The Big Bang Theory in Showfinder: poster, rating, summary, the TVmaze show id and the Episodes tab](docs/screenshots/tvmaze_show.jpg)

## Purpose

Showfinder is a small web app that uses the open TVmaze API. You type the name of a TV show and see its episodes, cast and seasons, or you look up what is on TV in a country on a given day. There is also a simpler terminal version (`main.py`) with the same basic features.

I built it for the class on 18 Nov 2026. The task was to build a small interface on top of the TVmaze API. The example in class was to type "big bang theory", press Enter and get the list of episodes. That needs two endpoints: one that turns the show name into the show's id, and one that gets the episodes for that id. The real goal was to understand which endpoints are called and why, so the README lists every endpoint the app uses (see [Data collection](#data-collection)).

V1 starts from what most people know: the name of a show. Searching by episode name, a list of valid country codes and faster suggestions are left for a later version (see [Limitations](#limitations-and-assistance)).

## Data collection

All data comes from the [TVmaze API](https://www.tvmaze.com/api), a free public API with information about TV shows, episodes, cast and TV schedules. It needs no account and no API key. Showfinder only reads data: it never sends or changes anything on TVmaze.

**How the app gets the data.** The page in your browser (`static/index.html`) does not talk to TVmaze directly. It asks the small Python server `app.py`, which runs on your own computer. `app.py` calls the functions in `tvmaze.py`, which sends the request to TVmaze and gets the answer back as JSON. The terminal version `main.py` uses the same `tvmaze.py`, so every request to TVmaze is written in one place.

browser → app.py → tvmaze.py → api.tvmaze.com → JSON back the same way

**Why the id.** Every search starts with a name, but the app only uses it once: the search endpoint turns the name into the show's id (for example, The Big Bang Theory is id 66). Every later request uses that number. The id is exact, while a name can be misspelled or match the wrong show.

**Endpoints used**

| Endpoint | What TVmaze sends back | Used for | Web / terminal |
|---|---|---|---|
| `/singlesearch/shows?q=NAME` | the best match for a name, including its id | Search button, terminal search | both |
| `/search/shows?q=NAME` | several matches for a name | suggestions while typing (first 6) | web |
| `/shows/{id}` | one show, found by its id | opening a show from a suggestion, "Recently viewed" or a "Top rated" card | web |
| `/shows/{id}/episodes` | all episodes of the show | Episodes tab | both |
| `/shows/{id}/cast` | actors and the characters they play | Cast tab | both |
| `/shows/{id}/seasons` | the seasons, with number of episodes and premiere dates | Seasons tab | both |
| `/shows/{id}/episodebynumber?season=S&number=N` | one episode | Find episode tab | both |
| `/schedule?country=CC&date=YYYY-MM-DD` | everything airing in one country on one day | TV schedule tab; "Top rated on TV today" (US schedule of today, sorted by rating) | both ("Top rated" web only) |

The schedule is the only endpoint that needs no show id, because it asks "what is on TV?" and not "tell me about this show". The posters are loaded directly from TVmaze's image server.

**Errors.** If TVmaze finds nothing (404), the app says so, for example "No show found ... Check the spelling." If there are too many requests (429), it waits 2 seconds and tries again, up to 3 times. Without internet it shows "Network problem: could not reach TVmaze."

**TVmaze's rules.** I checked the official API page (tvmaze.com/api) in December 2026. The data is licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) and may be used as long as TVmaze is credited. Showfinder does this with a link in the footer of the page and a credit line in the terminal version. TVmaze allows at least 20 requests every 10 seconds and recommends waiting a few seconds after a 429 error before trying again, which is what Showfinder does.

## Data persistence

Showfinder saves only one thing: the **"Recently viewed"** list on the start page.

| What | Where | Why |
|---|---|---|
| the last 8 shows you opened, each as its id and name, e.g. `{ id: 66, name: "The Big Bang Theory" }` | your browser's `localStorage` (key `recent`), only in this browser on this computer | so you can open a show again with one click; the id is enough to load everything else |

The list is filled when a show page opens (from a search, a suggestion or a card). It saves the show's name as TVmaze spells it, not the text you typed in the search box.

Nothing else is stored. The server `app.py` and the terminal version `main.py` keep no data and use no database: every show, episode list and schedule is fetched from TVmaze again each time, so it is always up to date. No account, no cookies and nothing is sent anywhere except the requests to TVmaze.

To clear the list, open the browser's developer tools on the Showfinder page (in Chrome: View → Developer → Developer Tools), go to **Application → Local storage → http://127.0.0.1:5001** and delete the entry `recent`. Clearing the browser's cookies and site data also removes it.

## User interaction

Start Showfinder (see [Setup](#setup)). It opens in your browser at http://127.0.0.1:5001. At the top there are two tabs, **Search a show** and **TV schedule**. Clicking the Showfinder logo always takes you back to the start page.

![Start page: search box, "Recently viewed" and "Top rated on TV today (US)"](docs/screenshots/tvmaze_screen.jpg)

**Start page**
- **Search box:** type a show name and press Enter or click **Search**. Showfinder opens the best match.
- **Suggestions:** after two letters, a list of up to 6 matching shows with poster and year appears under the search box (after a short pause). Click one to open it. Esc closes the list.
- **Recently viewed:** the last shows you opened. Click one to open it again (see [Data persistence](#data-persistence)).
- **Top rated on TV today (US):** the 12 best-rated shows airing in the US today. Click a card to open the show. Other countries are in the TV schedule tab.

![Suggestions while typing "Big"](docs/screenshots/tvmaze_search.jpg)

**Show page** (see the picture at the top of this README)
- Poster, rating, years, network, status, genres and a short summary.
- The line "TVmaze show id: 66 (used for every request below)" shows the id that all four tabs use.
- **Episodes:** one button per season. Each episode shows its code (e.g. S01E01), title, air date, length and summary.
- **Cast:** the actors with photos and the characters they play.
- **Seasons:** every season with its number of episodes and premiere date.
- **Find episode:** type a season and episode number and click **Find** to see that one episode.
- **← Back to start** returns to the start page.

![TV schedule for the US on one day](docs/screenshots/tvmaze_schedule.jpg)

**TV schedule**
- Type a two-letter country code (e.g. `US`, `GB`, `DE`), pick a date (today by default) and click **Show schedule**.
- You get everything airing in that country that day, sorted by time. Click a row to open that show.

**Terminal version.** Start it with `python main.py` (see [Setup](#setup)). It asks one question at a time. Type your answer and press Enter after each one.

1. The main menu asks `1 = search a show, 2 = TV schedule, 0 = quit:`. Type `1` and press Enter.
2. It asks `Show name:`. Type the name, e.g. `The Big Bang Theory`, and press Enter. It answers `Found: The Big Bang Theory (id 66)`.
3. Now a second menu asks `1 = episodes, 2 = cast, 3 = seasons, 4 = one episode, 0 = back:`. Type one number and press Enter:
   - `1` lists all episodes (e.g. `S01E01  Pilot`), `2` the cast, `3` the seasons.
   - `4` asks `Season number:` and then `Episode number:`. Type a number each time, e.g. `1` and `1`.
   - After each answer, the same menu comes back, so you can pick another number for the same show. `0` goes back to the main menu.
4. For the TV schedule, type `2` in the main menu. It asks `Country code (e.g. US, GB, DE) [US]:` and then `Date YYYY-MM-DD [today's date]:`. Press Enter without typing anything to use the value in brackets. It lists the first 20 shows airing that day.
5. Type `0` in the main menu to quit.

Example:

    1 = search a show, 2 = TV schedule, 0 = quit: 1
    Show name: The Big Bang Theory
    Found: The Big Bang Theory (id 66)
    1 = episodes, 2 = cast, 3 = seasons, 4 = one episode, 0 = back: 4
    Season number: 1
    Episode number: 1
    S01E01  Pilot  (aired 2007-09-24)

Suggestions, "Top rated" and "Recently viewed" are only in the web app.

## Setup

**Requirements:** Python 3.10 or newer ([download](https://www.python.org/downloads/)) and an internet connection. I tested it with Python 3.14.3 on macOS. Windows (`start.bat`) was not tested.

**Dependencies:** listed with exact versions in `requirements.txt`: Flask (the small web server) and requests (for the calls to TVmaze), plus the packages they need. The start files below install them for you.

**Configuration:** Not applicable. TVmaze is an open API, so there is no API key, no `.env` file and no settings to fill in.

1. **Get the code.** On GitHub click **Code → Download ZIP** and unzip it, or clone the repository with git. Then open the `tvmaze-api` folder.
2. **Start it the easy way:**
   - **Mac:** double-click `start.command`. The first time, macOS says "start.command" Not Opened, because the file is not signed by Apple. Click **Done**, then open **System Settings → Privacy & Security**, scroll down and click **Open Anyway** next to `start.command`, and confirm with **Open Anyway** once more. Or open Terminal in the `tvmaze-api` folder and run `bash start.command`.
   - **Windows:** double-click `start.bat`.

   The first start takes about 30 seconds: it creates a virtual environment (`.venv`) inside the folder and installs the packages. Then the browser opens Showfinder at http://127.0.0.1:5001.
3. **Or start it by hand** in a terminal, from the `tvmaze-api` folder:

   Mac:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python app.py        # web app, opens http://127.0.0.1:5001
   python main.py       # or: terminal version
   ```
   Windows:
   ```bat
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   python main.py   # or: terminal version
   ```
   The first three lines are needed only once. Next time, only activate the environment (line 2) and start the app.
4. **Stop it:** close the Terminal (Mac) or Command Prompt (Windows) window, or press Ctrl+C in it.

If you see "Address already in use", Showfinder (or another program) is already running on port 5001. Close the other Terminal (Mac) or Command Prompt (Windows) window and start again.

## Learning

**What I learned.** The main thing I learned is to connect to an API with the exact id, not with text. The id is an exact number that the system can easily find. A text might be written wrongly and lead to wrong connections. In Showfinder the name is only used once: the search turns "The Big Bang Theory" into id 66, and episodes, cast and seasons are all asked for with 66. I can even see this in my own screenshot of the start page: "Big Bag" and "Big bang" under "Recently viewed" are not The Big Bang Theory, but two other real shows that TVmaze found for slightly different names.

**Starting with a new API.** If I got a new API now, I would first check its rules: do I need a key, how many requests am I allowed to send, and how must I credit the data? For TVmaze the answers are: no key, at least 20 requests every 10 seconds, and a credit with a link to TVmaze. Knowing this first tells me what the app has to do, for example wait and try again when there are too many requests.

**A challenge and how I approached it.** The suggestions under the search box appear with a short delay. When I tested Showfinder, this felt a bit unsmooth, and I asked myself if I had to improve it. I decided it is fine as it is for V1: the suggestions work, and making them faster is something for a later version. I learned that not every small thing has to be fixed right away, as long as I write it down for later.

**Deciding what goes into V1.** The same question came up for features. I started with what most people know: the name of a show. Sometimes you might want to go directly to one episode, by searching for its name. I left that for a later version, together with a list of country codes that work in the TV schedule. One takeaway from class was "closing the scope": solve exactly the problem you want to solve. For me this meant a clear starting point for V1 and a list of what comes later.

## Limitations and assistance

**Limitations of V1**
- **The terminal version works, but its number menus are not intuitive.** I found them confusing myself. The web app is the main way to use Showfinder.
- **Suggestions appear with a short delay** (see Learning). The page waits a quarter of a second after the last key on purpose, then asks TVmaze. Making this faster is for a later version.
- **An unknown country code** in the TV schedule (e.g. `UK` instead of `GB`) gives only a general message, "TVmaze returned an error (422)", instead of a clear hint. A list of valid country codes is for a later version.
- **Searching by episode name** is not possible: every search starts with the show name.
- In the terminal version, an error inside a show's menu (e.g. the internet drops while loading episodes) shows a message and goes back to the main menu, not to the show's menu.
- Showfinder does not send its own name to TVmaze with each request (a "User-Agent"). TVmaze recommends this but does not require it.
- Tested on macOS only. `start.bat` for Windows was not tested. The retry after a "too many requests" error (429) was only checked by reading the code, because it cannot be triggered safely.

**Assistance**
- **AI tools:** Claude Cowork, to create my API learning sheet in class (a short document explaining what an API is). Claude Code in VS Code, to build Showfinder. No other AI tools.
- **Planning:** I gave Claude Code the task from class, and it wrote `CLAUDE.md` from that: the core feature, the extensions, and rules for working step by step with a commit after each step.
- **Code:** Claude Code wrote and ran all the code (every step commit is marked as co-authored by Claude). I did not edit the code myself. I decided on the features, including the extras like suggestions and "Top rated", and tested the app in the browser.
- **This README and the audit:** Claude Code helped me run the audit, fix the terminal version (it used to quit after any error), crop the screenshots and write this README. The Learning section is based on my own answers. Claude also read TVmaze's API page for its rules (see [Data collection](#data-collection)).
- **Other sources:** no tutorials, no other websites and no external code.

## Files

| File | What it does |
|---|---|
| `tvmaze.py` | all requests to TVmaze and the error handling, used by both versions |
| `app.py` | the small web server: the browser page asks it, it asks TVmaze |
| `static/index.html` | the web page (layout, buttons, suggestions, "Recently viewed") |
| `main.py` | the terminal version |
| `start.command`, `start.bat` | double-click start files for Mac and Windows |
| `requirements.txt` | the Python packages with exact versions |
| `CLAUDE.md` | the task and working rules I gave Claude Code |
| `docs/screenshots/` | the pictures in this README |

Data provided by [TVmaze.com](https://www.tvmaze.com), licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
