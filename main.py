"""TVmaze episode lister - Step 5: schedule.

Type a show name -> get the list of its episodes.
Data: TVmaze (https://www.tvmaze.com), licensed CC BY-SA 4.0.
"""

import datetime
import time

import requests

BASE_URL = "https://api.tvmaze.com"
CREDIT = "Data provided by TVmaze.com (https://www.tvmaze.com), licensed CC BY-SA 4.0."


class ShowNotFound(Exception):
    """The API answered 404: nothing exists for this request."""


def get_json(path, params=None, retries=3):
    """One place for ALL API calls, so error handling is written only once."""
    for _ in range(retries):
        try:
            response = requests.get(BASE_URL + path, params=params, timeout=10)
        except requests.exceptions.RequestException:
            raise SystemExit("Network problem: could not reach TVmaze. Check your internet.")

        if response.status_code == 404:
            raise ShowNotFound()
        if response.status_code == 429:  # too many requests -> wait, then try again
            print("Too many requests, waiting 2 seconds...")
            time.sleep(2)
            continue
        response.raise_for_status()  # any other error (500, ...) stops here
        return response.json()

    raise SystemExit("TVmaze is rate-limiting us. Please try again in a minute.")


def find_show(name):
    """Call 1: search by name. Returns the show as a dict (it contains the id)."""
    return get_json("/singlesearch/shows", params={"q": name})


def get_episodes(show_id):
    """Call 2: get all episodes of a show using its id."""
    return get_json(f"/shows/{show_id}/episodes")


def get_cast(show_id):
    """Call 3: get the cast of a show using its id."""
    return get_json(f"/shows/{show_id}/cast")


def get_seasons(show_id):
    """Call 4: get the seasons of a show using its id."""
    return get_json(f"/shows/{show_id}/seasons")


def get_episode_by_number(show_id, season, number):
    """Call 5: get ONE episode by season and episode number."""
    return get_json(
        f"/shows/{show_id}/episodebynumber", params={"season": season, "number": number}
    )


def show_episodes(show):
    for episode in get_episodes(show["id"]):
        print(f"S{episode['season']:02d}E{episode['number']:02d}  {episode['name']}")


def show_cast(show):
    for entry in get_cast(show["id"]):
        print(f"{entry['person']['name']}  as  {entry['character']['name']}")


def show_seasons(show):
    for season in get_seasons(show["id"]):
        print(f"Season {season['number']}: {season['episodeOrder']} episodes (premiere {season['premiereDate']})")


def show_one_episode(show):
    season = input("Season number: ").strip()
    number = input("Episode number: ").strip()
    if not (season.isdigit() and number.isdigit()):
        print("Please type numbers only.")
        return
    try:
        ep = get_episode_by_number(show["id"], season, number)
    except ShowNotFound:
        print("That episode does not exist.")
        return
    print(f"\nS{ep['season']:02d}E{ep['number']:02d}  {ep['name']}  (aired {ep['airdate']})")


def get_schedule(country, date):
    """Call 6: what airs in a country on a day. No show id needed here!"""
    return get_json("/schedule", params={"country": country, "date": date})


def show_schedule():
    country = input("Country code (e.g. US, GB, DE) [US]: ").strip().upper() or "US"
    today = datetime.date.today().isoformat()
    date = input(f"Date YYYY-MM-DD [{today}]: ").strip() or today
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        print("Date must look like 2026-11-18.")
        return

    items = get_schedule(country, date)
    if not items:
        print("Nothing found for that country and date.")
        return
    print(f"\nAiring in {country} on {date} (first 20):\n")
    for item in sorted(items, key=lambda x: x["airtime"] or "")[:20]:
        print(f"{item['airtime'] or '--:--'}  {item['show']['name']} - S{item['season']:02d}E{item['number'] or 0:02d} {item['name']}")


def search_show():
    name = input("Show name: ").strip()
    if not name:
        print("Please type a show name.")
        return
    try:
        show = find_show(name)
    except ShowNotFound:
        print(f'No show found for "{name}". Check the spelling.')
        return

    print(f"\nFound: {show['name']} (id {show['id']})")
    while True:
        choice = input("\n1 = episodes, 2 = cast, 3 = seasons, 4 = one episode, 0 = back: ").strip()
        print()
        if choice == "1":
            show_episodes(show)
        elif choice == "2":
            show_cast(show)
        elif choice == "3":
            show_seasons(show)
        elif choice == "4":
            show_one_episode(show)
        elif choice == "0":
            return
        else:
            print("Please type 1, 2, 3, 4 or 0.")


def main():
    while True:
        choice = input("\n1 = search a show, 2 = TV schedule, 0 = quit: ").strip()
        print()
        if choice == "1":
            search_show()
        elif choice == "2":
            show_schedule()
        elif choice == "0":
            break
        else:
            print("Please type 1, 2 or 0.")

    print(f"\n{CREDIT}")


if __name__ == "__main__":
    main()
