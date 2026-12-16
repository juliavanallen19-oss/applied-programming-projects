"""TVmaze terminal app. (For the web interface, run app.py instead.)

Data: TVmaze (https://www.tvmaze.com), licensed CC BY-SA 4.0.
"""

import datetime

from tvmaze import (
    CREDIT,
    ApiError,
    NotFound,
    find_show,
    get_cast,
    get_episode_by_number,
    get_episodes,
    get_schedule,
    get_seasons,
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
    except NotFound:
        print("That episode does not exist.")
        return
    print(f"\nS{ep['season']:02d}E{ep['number']:02d}  {ep['name']}  (aired {ep['airdate']})")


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
    except NotFound:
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
        try:
            if choice == "1":
                search_show()
            elif choice == "2":
                show_schedule()
            elif choice == "0":
                break
            else:
                print("Please type 1, 2 or 0.")
        except ApiError as error:  # e.g. no internet: show the message, then back to the menu
            print(f"Error: {error}")

    print(f"\n{CREDIT}")


if __name__ == "__main__":
    main()
