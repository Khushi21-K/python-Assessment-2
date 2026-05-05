"""
Q3: Characters of Ice and Fire
- Fetches characters from API (limited to 10 for demo)
- Counts TV series appearances per character
- Sorts by number of appearances (descending)
- Saves sorted data to an Excel file
"""

import requests
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

API_URL = "https://anapioficeandfire.com/api/characters"

MOCK_CHARACTERS = [
    {"name": "Jon Snow", "gender": "Male", "culture": "Northmen", "born": "283 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 5", "Season 6", "Season 7", "Season 8"]},
    {"name": "Daenerys Targaryen", "gender": "Female", "culture": "Valyrian", "born": "283 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 5", "Season 6", "Season 7", "Season 8"]},
    {"name": "Tyrion Lannister", "gender": "Male", "culture": "Westermen", "born": "263 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 5", "Season 6", "Season 7", "Season 8"]},
    {"name": "Cersei Lannister", "gender": "Female", "culture": "Westermen", "born": "262 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 5", "Season 6", "Season 7", "Season 8"]},
    {"name": "Arya Stark", "gender": "Female", "culture": "Northmen", "born": "289 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 5", "Season 6", "Season 7", "Season 8"]},
    {"name": "Sansa Stark", "gender": "Female", "culture": "Northmen", "born": "286 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 5", "Season 6", "Season 7"]},
    {"name": "Bran Stark", "gender": "Male", "culture": "Northmen", "born": "290 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 6", "Season 7", "Season 8"]},
    {"name": "Jaime Lannister", "gender": "Male", "culture": "Westermen", "born": "266 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 5", "Season 7", "Season 8"]},
    {"name": "Theon Greyjoy", "gender": "Male", "culture": "Ironborn", "born": "278 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 6", "Season 7"]},
    {"name": "Jorah Mormont", "gender": "Male", "culture": "Northmen", "born": "246 AC", "tvSeries": ["Season 1", "Season 2", "Season 3", "Season 4", "Season 5", "Season 7"]},
]

def fetch_characters(page_size=10):
    """Fetch limited characters from the API (falls back to mock data if unavailable)."""
    try:
        params = {"pageSize": page_size}
        response = requests.get(API_URL, params=params, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[Warning] API unavailable ({e}). Using mock data.")
        return MOCK_CHARACTERS[:page_size]

def process_characters(characters):
    """Extract character info and count TV series appearances."""
    data = []
    for char in characters:
        name = char.get("name") or char.get("aliases", ["Unknown"])[0]
        gender = char.get("gender", "Unknown")
        culture = char.get("culture", "Unknown")
        born = char.get("born", "Unknown")
        tv_series = char.get("tvSeries", [])
        # Count only non-empty season entries
        appearances = len([s for s in tv_series if s.strip()])
        data.append({
            "name": name,
            "gender": gender,
            "culture": culture,
            "born": born,
            "appearances": appearances,
            "seasons": ", ".join([s for s in tv_series if s.strip()]) or "None"
        })
    return data

def sort_by_appearances(data):
    """Sort characters by number of TV appearances (descending)."""
    return sorted(data, key=lambda x: x["appearances"], reverse=True)

def save_to_excel(data, filename="characters.xlsx"):
    """Write sorted character data to an Excel file."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Characters"

    # Header styling
    headers = ["Name", "Gender", "Culture", "Born", "Appearances", "Seasons"]
    header_fill = PatternFill(start_color="1F3864", end_color="1F3864", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")

    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    # Data rows
    for row_idx, char in enumerate(data, start=2):
        ws.cell(row=row_idx, column=1, value=char["name"])
        ws.cell(row=row_idx, column=2, value=char["gender"])
        ws.cell(row=row_idx, column=3, value=char["culture"])
        ws.cell(row=row_idx, column=4, value=char["born"])
        ws.cell(row=row_idx, column=5, value=char["appearances"])
        ws.cell(row=row_idx, column=6, value=char["seasons"])

    # Auto-fit column widths
    for col in ws.columns:
        max_len = max((len(str(cell.value)) for cell in col if cell.value), default=10)
        ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 40)

    wb.save(filename)
    print(f"Data saved to '{filename}'")

def main():
    print("Fetching characters from API...")
    characters = fetch_characters(page_size=10)  # Using only 10 records

    data = process_characters(characters)
    sorted_data = sort_by_appearances(data)

    print("\nCharacters sorted by TV appearances:")
    for char in sorted_data:
        print(f"  {char['name']} — Appearances: {char['appearances']} | Seasons: {char['seasons']}")

    save_to_excel(sorted_data)

if __name__ == "__main__":
    main()
