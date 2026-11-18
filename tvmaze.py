"""All TVmaze API calls live here. Used by the terminal app (main.py) and the web app (app.py).

Data: TVmaze (https://www.tvmaze.com), licensed CC BY-SA 4.0.
"""

import time

import requests

BASE_URL = "https://api.tvmaze.com"
CREDIT = "Data provided by TVmaze.com (https://www.tvmaze.com), licensed CC BY-SA 4.0."


class ApiError(Exception):
    """Something went wrong. Has a readable message and an HTTP-style status code."""

    def __init__(self, message, status=500):
        super().__init__(message)
        self.status = status


class NotFound(ApiError):
    """The API answered 404: nothing exists for this request."""

    def __init__(self):
        super().__init__("Nothing found.", 404)


def get_json(path, params=None, retries=3):
    """One place for ALL API calls, so error handling is written only once."""
    for _ in range(retries):
        try:
            response = requests.get(BASE_URL + path, params=params, timeout=10)
        except requests.exceptions.RequestException:
            raise ApiError("Network problem: could not reach TVmaze. Check your internet.", 503)

        if response.status_code == 404:
            raise NotFound()
        if response.status_code == 429:  # too many requests -> wait, then try again
            time.sleep(2)
            continue
        if not response.ok:
            raise ApiError(f"TVmaze returned an error ({response.status_code}).", 502)
        return response.json()

    raise ApiError("TVmaze is rate-limiting us. Please try again in a minute.", 429)


def find_show(name):
    """Search by name. Returns the show as a dict (it contains the id)."""
    return get_json("/singlesearch/shows", params={"q": name})


def search_shows(name):
    """Search by name, returns SEVERAL matches (best first). Used for suggestions."""
    return get_json("/search/shows", params={"q": name})


def get_show(show_id):
    """Get one show directly by its id."""
    return get_json(f"/shows/{show_id}")


def get_episodes(show_id):
    return get_json(f"/shows/{show_id}/episodes")


def get_cast(show_id):
    return get_json(f"/shows/{show_id}/cast")


def get_seasons(show_id):
    return get_json(f"/shows/{show_id}/seasons")


def get_episode_by_number(show_id, season, number):
    return get_json(
        f"/shows/{show_id}/episodebynumber", params={"season": season, "number": number}
    )


def get_schedule(country, date):
    """What airs in a country on a day. No show id needed."""
    return get_json("/schedule", params={"country": country, "date": date})
