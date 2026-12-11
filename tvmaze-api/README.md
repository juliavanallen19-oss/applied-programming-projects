# TvMaze-API

Small Python program using the open [TVmaze API](https://www.tvmaze.com/api) (no API key needed).

## Quick start (for reviewers)

Needs [Python 3](https://www.python.org/downloads/) installed. Then:

- **Mac:** double-click `start.command`
  (if macOS blocks it: right-click -> Open, or run `bash start.command` in Terminal)
- **Windows:** double-click `start.bat`
- **Any system, manually:**
  ```bash
  python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
  pip install -r requirements.txt
  python app.py
  ```

The first start takes ~30 seconds (installs the packages). The browser opens at http://127.0.0.1:5001.

## Run

```bash
cd /Users/juliavanallen/Uni/TVMaze-API/TvMaze-API
source .venv/bin/activate          # turn on the virtual environment
python app.py      # web interface: opens http://127.0.0.1:5001 in your browser (stop with Ctrl+C)
python main.py     # or: simple terminal version
```

(First time on a new computer: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`)

## Files
- `tvmaze.py` - all API calls and error handling
- `app.py` + `static/index.html` - web interface (Flask)
- `main.py` - terminal version

## Features and endpoints

| Menu | Endpoint |
|------|----------|
| find show (name -> id) | `/singlesearch/shows?q=NAME` |
| suggestions while typing (several matches) | `/search/shows?q=NAME` |
| open a show by id | `/shows/{id}` |
| episodes | `/shows/{id}/episodes` |
| cast | `/shows/{id}/cast` |
| seasons | `/shows/{id}/seasons` |
| one episode | `/shows/{id}/episodebynumber?season=S&number=N` |
| TV schedule | `/schedule?country=US&date=YYYY-MM-DD` |

Errors handled: 404 (not found), 429 (rate limit, retries), network problems.

Data provided by [TVmaze.com](https://www.tvmaze.com), licensed CC BY-SA 4.0.
