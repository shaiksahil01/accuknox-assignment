import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_NAME = "books.db"


def get_books_from_api():
    """Call the Open Library API and return a list of books."""
    params = {
        "q": "python",          # search keyword
        "limit": 20,            # only grab 20 books
        "fields": "title,author_name,first_publish_year",
    }

    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()  # stop here if the API returned an error

    data = response.json()
    books = []

    for item in data["docs"]:
        title = item.get("title")
        # a book can have many authors, so join them into one string
        authors = ", ".join(item.get("author_name", ["Unknown"]))
        year = item.get("first_publish_year")
        books.append((title, authors, year))

    return books


def create_table(conn):
    # UNIQUE stops the same book from being saved twice
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            year INTEGER,
            UNIQUE(title, author)
        )
    """)


def save_books(conn, books):
    # INSERT OR IGNORE skips duplicates instead of crashing
    conn.executemany(
        "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
        books,
    )
    conn.commit()


def show_books(conn):
    rows = conn.execute("SELECT title, author, year FROM books ORDER BY year").fetchall()

    print(f"{'Title':45} {'Author':30} Year")
    print("-" * 85)
    for title, author, year in rows:
        print(f"{title[:44]:45} {author[:29]:30} {year or 'N/A'}")


def main():
    conn = sqlite3.connect(DB_NAME)
    create_table(conn)

    try:
        books = get_books_from_api()
    except requests.RequestException as err:
        print("Could not reach the API:", err)
        print("Showing whatever is already in the database.")
    else:
        save_books(conn, books)

    show_books(conn)
    conn.close()


if __name__ == "__main__":
    main()
