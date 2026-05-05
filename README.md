# Ice and Fire API — Python Coding Assignment

## Overview
Three Python scripts solving API-based data processing tasks using the [An API of Ice and Fire](https://anapioficeandfire.com/).

> **Note:** Each script fetches a **small subset of data** (5–10 records) to keep execution fast and output readable.

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.8+ | Core language |
| `requests` | HTTP API calls |
| `csv` (stdlib) | CSV file writing |
| `openpyxl` | Excel file creation |

---

## File Structure

```
├── q1_houses.py       # Q1: Houses — text file output
├── q2_books.py        # Q2: Books  — CSV file output
├── q3_characters.py   # Q3: Characters — Excel file output
├── README.md
```

---

## Setup

```bash
pip install requests openpyxl
```

---

## Running

```bash
python q1_houses.py     # Generates houses.txt
python q2_books.py      # Generates books.csv
python q3_characters.py # Generates characters.xlsx
```

---

## Question Summaries

### Q1 — Houses (`q1_houses.py`)
- Fetches 5 houses from the API
- Extracts **name** and **region**
- Sorts alphabetically by house name
- Saves to `houses.txt`

### Q2 — Books (`q2_books.py`)
- Fetches 5 books from the API
- Builds dictionary: `{book_name: [pages, release_date, ISBN, publisher]}`
- Saves to `books.csv`

### Q3 — Characters (`q3_characters.py`)
- Fetches 10 characters from the API
- Counts TV series appearances per character
- Sorts by appearance count (descending)
- Saves styled data to `characters.xlsx`

---

## Best Practices Followed
- Functions are single-responsibility and well-named
- All API calls use `.raise_for_status()` for error handling
- Data limits are clearly set via `page_size` parameter
- Excel output includes styled headers for readability
