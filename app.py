"""TVmaze web app. Run: python app.py  -> opens http://127.0.0.1:5001

The browser page (static/index.html) talks to THIS server, and this server talks to TVmaze.
Data: TVmaze (https://www.tvmaze.com), licensed CC BY-SA 4.0.
"""

import datetime
import threading
import webbrowser

from flask import Flask, jsonify, request

import tvmaze

app = Flask(__name__, static_folder="static", static_url_path="/static")


@app.errorhandler(tvmaze.ApiError)
def handle_api_error(error):
    return jsonify(error=str(error)), error.status


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.route("/api/search")
def search():
    name = request.args.get("q", "").strip()
    if not name:
        return jsonify(error="Please type a show name."), 400
    try:
        return jsonify(tvmaze.find_show(name))
    except tvmaze.NotFound:
        return jsonify(error=f'No show found for "{name}". Check the spelling.'), 404


@app.route("/api/suggest")
def suggest():
    name = request.args.get("q", "").strip()
    if len(name) < 2:
        return jsonify([])
    results = tvmaze.search_shows(name)[:6]
    return jsonify([
        {
            "id": r["show"]["id"],
            "name": r["show"]["name"],
            "year": (r["show"].get("premiered") or "")[:4],
            "image": (r["show"].get("image") or {}).get("medium"),
        }
        for r in results
    ])


@app.route("/api/trending")
def trending():
    """Best-rated shows airing today in the US (from the schedule endpoint)."""
    today = datetime.date.today().isoformat()
    shows = {}
    for item in tvmaze.get_schedule("US", today):
        s = item["show"]
        if s.get("image") and (s.get("rating") or {}).get("average"):
            shows[s["id"]] = s
    best = sorted(shows.values(), key=lambda s: s["rating"]["average"], reverse=True)[:12]
    return jsonify([
        {"id": s["id"], "name": s["name"], "image": s["image"]["medium"], "rating": s["rating"]["average"]}
        for s in best
    ])


@app.route("/api/show/<int:show_id>")
def show_by_id(show_id):
    try:
        return jsonify(tvmaze.get_show(show_id))
    except tvmaze.NotFound:
        return jsonify(error="Show not found."), 404


@app.route("/api/show/<int:show_id>/episodes")
def episodes(show_id):
    return jsonify(tvmaze.get_episodes(show_id))


@app.route("/api/show/<int:show_id>/cast")
def cast(show_id):
    return jsonify(tvmaze.get_cast(show_id))


@app.route("/api/show/<int:show_id>/seasons")
def seasons(show_id):
    return jsonify(tvmaze.get_seasons(show_id))


@app.route("/api/show/<int:show_id>/episode")
def episode(show_id):
    season = request.args.get("season", "")
    number = request.args.get("number", "")
    if not (season.isdigit() and number.isdigit()):
        return jsonify(error="Season and episode must be numbers."), 400
    try:
        return jsonify(tvmaze.get_episode_by_number(show_id, season, number))
    except tvmaze.NotFound:
        return jsonify(error="That episode does not exist."), 404


@app.route("/api/schedule")
def schedule():
    country = request.args.get("country", "US").strip().upper() or "US"
    date = request.args.get("date", "").strip() or datetime.date.today().isoformat()
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        return jsonify(error="Date must look like 2026-11-18."), 400
    return jsonify(tvmaze.get_schedule(country, date))


if __name__ == "__main__":
    threading.Timer(1, lambda: webbrowser.open("http://127.0.0.1:5001")).start()
    app.run(port=5001)
