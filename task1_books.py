"""Task 1: fetch books from Open Library, store in SQLite, print them.

Assumption: Open Library's search API stands in for "an external books API".
"""
import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_FILE = "books.db"


def fetch_books(query="python", limit=20):
    params = {"q": query, "limit": limit,
              "fields": "title,author_name,first_publish_year"}
    resp = requests.get(API_URL, params=params, timeout=10)
    resp.raise_for_status()
    books = []
    for doc in resp.json().get("docs", []):
        title = doc.get("title")
        if not title:
            continue  # skip records with no title
        authors = doc.get("author_name") or ["Unknown"]
        books.append((title, authors[0], doc.get("first_publish_year")))
    return books


def save_books(books):
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT,
                year INTEGER,
                UNIQUE(title, author)
            )""")
        conn.executemany(
            "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
            books)


def show_books():
    with sqlite3.connect(DB_FILE) as conn:
        rows = conn.execute(
            "SELECT title, author, year FROM books ORDER BY year").fetchall()
    for title, author, year in rows:
        print(f"{year or 'n/a':>5} | {title} | {author}")
    print(f"\n{len(rows)} books in database")


if __name__ == "__main__":
    try:
        save_books(fetch_books())
    except requests.RequestException as e:
        print(f"API request failed: {e}")
    show_books()
