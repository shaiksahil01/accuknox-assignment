# Task 1: Books API to SQLite

This script grabs a list of Python books from the Open Library API, saves
them in a local SQLite database, and then prints what ended up in the database.

## How it works
I send one request to Open Library's search endpoint and pull out the title,
author(s) and first publication year for each book. Those go into `books.db`.
I put a UNIQUE rule on title + author, so running the script again doesn't
create duplicates. At the end it reads everything back from the database
(not from the API response) and prints it as a table, which shows the
storage step really worked.

## Running it
```
pip install -r requirements.txt
python main.py
```

## Assumptions I made
- You're on Python 3.10 or newer.
- Open Library is public, so there's no API key to deal with.
- If a book has no author I show "Unknown", and if it has no year I show "N/A".
- Same title and same author counts as the same book. That's why I get
  18 rows even though I ask for 20.
- If the API is down, the script says so and prints whatever is already
  saved from earlier runs.

## Files
- `main.py`: the script
- `books.db`: created on the first run
- `requirements.txt`: just `requests`

## Output
![Books API and SQLite Output](<Screenshot 2026-11-30 105903-1.png>)