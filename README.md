# TvMaze-API

Small Python program using the open [TVmaze API](https://www.tvmaze.com/api) (no API key needed).

## Run

```bash
cd /Users/juliavanallen/Uni/TVMaze-API/TvMaze-API
source .venv/bin/activate          # turn on the virtual environment
python main.py
```

(First time on a new computer: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`)

## Features and endpoints

| Menu | Endpoint |
|------|----------|
| find show (name -> id) | `/singlesearch/shows?q=NAME` |
| episodes | `/shows/{id}/episodes` |
| cast | `/shows/{id}/cast` |
| seasons | `/shows/{id}/seasons` |
| one episode | `/shows/{id}/episodebynumber?season=S&number=N` |
| TV schedule | `/schedule?country=US&date=YYYY-MM-DD` |

Errors handled: 404 (not found), 429 (rate limit, retries), network problems.

Data provided by [TVmaze.com](https://www.tvmaze.com), licensed CC BY-SA 4.0.
