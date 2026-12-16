# Applied Programming & AI in Technology: individual submission

This repository is my individual coursework for the course Applied Programming & AI in
Technology. It contains the three projects from class, one folder each.

## The projects

1. [**Momentum Dash replica**](momentum/): Momentum Focus, my own Chrome extension that
   replaces the new-tab page with the time, a greeting, one focus for today and a background
   picture.
2. [**Books to Scrape**](book-scraper/): a Python scraper that collects 50 books from
   books.toscrape.com, stores them in a Supabase database and shows them on a web page
   (Bookmark).
3. [**TVmaze API: Showfinder**](tvmaze-api/): a small web app (and a terminal version) that
   uses the open TVmaze API to show a TV show's episodes, cast and seasons, and what is on TV
   in a country on a given day.

## How the repository is organized

- One folder per project. Each folder has its own **README.md** (purpose, data collection and
  persistence, user interaction, setup, what I learned, limitations, assistance and
  screenshots) and its own **AUDIT.md** (the publication audit: what was
  checked, issues found, fixes made, remaining limitations).
- The projects were first built in three separate repositories. I combined them here with
  `git subtree`, so each folder keeps its full commit history.
- To try a project, open its folder and follow the **Setup** section of its README.

## Notes

- Momentum Focus is a class exercise inspired by the Momentum browser extension. It is not
  affiliated with Momentum and uses none of its code or images.
- This is coursework and has no licence: you are welcome to read the code, but please ask
  before reusing it.
