"""TVmaze episode lister - Step 3: menu + cast.

Type a show name -> get the list of its episodes.
Data: TVmaze (https://www.tvmaze.com), licensed CC BY-SA 4.0.
"""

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


def show_episodes(show):
    for episode in get_episodes(show["id"]):
        print(f"S{episode['season']:02d}E{episode['number']:02d}  {episode['name']}")


def show_cast(show):
    for entry in get_cast(show["id"]):
        print(f"{entry['person']['name']}  as  {entry['character']['name']}")


def main():
    name = input("Show name: ").strip()
    if not name:
        raise SystemExit("Please type a show name.")

    try:
        show = find_show(name)
    except ShowNotFound:
        raise SystemExit(f'No show found for "{name}". Check the spelling.')

    print(f"\nFound: {show['name']} (id {show['id']})")

    while True:
        choice = input("\n1 = episodes, 2 = cast, 0 = quit: ").strip()
        print()
        if choice == "1":
            show_episodes(show)
        elif choice == "2":
            show_cast(show)
        elif choice == "0":
            break
        else:
            print("Please type 1, 2 or 0.")

    print(f"\n{CREDIT}")


if __name__ == "__main__":
    main()
