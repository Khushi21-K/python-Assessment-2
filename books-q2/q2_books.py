"""
Q2: Books of Ice and Fire
- Fetches books from API (limited to 5 for demo)
- Creates a dictionary: {book_name: [pages, date_of_release, ISBN, publisher]}
- Saves dictionary to a CSV file
"""

import requests
import csv

API_URL = "https://anapioficeandfire.com/api/books"

MOCK_BOOKS = [
    {"name": "A Game of Thrones", "numberOfPages": 694, "released": "1996-08-01T00:00:00", "isbn": "978-0553103540", "publisher": "Bantam Books"},
    {"name": "A Clash of Kings", "numberOfPages": 768, "released": "1998-11-16T00:00:00", "isbn": "978-0553108033", "publisher": "Bantam Books"},
    {"name": "A Storm of Swords", "numberOfPages": 973, "released": "2000-10-31T00:00:00", "isbn": "978-0553106633", "publisher": "Bantam Books"},
    {"name": "A Feast for Crows", "numberOfPages": 753, "released": "2005-10-17T00:00:00", "isbn": "978-0553801507", "publisher": "Bantam Books"},
    {"name": "A Dance with Dragons", "numberOfPages": 1056, "released": "2011-07-12T00:00:00", "isbn": "978-0553801477", "publisher": "Bantam Books"},
]

def fetch_books(page_size=5):
    """Fetch limited books from the API (falls back to mock data if unavailable)."""
    try:
        params = {"pageSize": page_size}
        response = requests.get(API_URL, params=params, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[Warning] API unavailable ({e}). Using mock data.")
        return MOCK_BOOKS[:page_size]

def build_book_dict(books):
    """Build dictionary: {name: [numberOfPages, released, isbn, publisher]}"""
    book_dict = {}
    for book in books:
        name = book.get("name", "Unknown")
        pages = book.get("numberOfPages", 0)
        released = book.get("released", "N/A")[:10]  # Date only
        isbn = book.get("isbn", "N/A")
        publisher = book.get("publisher", "N/A")
        book_dict[name] = [pages, released, isbn, publisher]
    return book_dict

def save_to_csv(book_dict, filename="books.csv"):
    """Write book dictionary to a CSV file."""
    headers = ["Book Name", "Pages", "Date of Release", "ISBN", "Publisher"]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for name, details in book_dict.items():
            writer.writerow([name] + details)

    print(f"Data saved to '{filename}'")

def main():
    print("Fetching books from API...")
    books = fetch_books(page_size=5)  # Using only 5 records

    book_dict = build_book_dict(books)

    print("\nBook Dictionary:")
    for name, details in book_dict.items():
        print(f"  {name}: Pages={details[0]}, Released={details[1]}, "
              f"ISBN={details[2]}, Publisher={details[3]}")

    save_to_csv(book_dict)

if __name__ == "__main__":
    main()
