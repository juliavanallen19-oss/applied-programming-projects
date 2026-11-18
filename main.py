"""TVmaze episode lister - Step 1: core feature.

Type a show name -> get the list of its episodes.
Data: TVmaze (https://www.tvmaze.com), licensed CC BY-SA 4.0.
"""

import requests

BASE_URL = "https://api.tvmaze.com"


def find_show(name):
    """Call 1: search by name. Returns the show as a dict (it contains the id)."""
    response = requests.get(f"{BASE_URL}/singlesearch/shows", params={"q": name})
    response.raise_for_status()  # stops with an error if the request failed
    return response.json()


def get_episodes(show_id):
    """Call 2: get all episodes of a show using its id."""
    response = requests.get(f"{BASE_URL}/shows/{show_id}/episodes")
    response.raise_for_status()
    return response.json()


def main():
    name = input("Show name: ")
    show = find_show(name)
    print(f"\nFound: {show['name']} (id {show['id']})\n")

    for episode in get_episodes(show["id"]):
        print(f"S{episode['season']:02d}E{episode['number']:02d}  {episode['name']}")


if __name__ == "__main__":
    main()
