"""
Q1: Houses of Ice and Fire
- Fetches houses from API (limited to 5 for demo)
- Saves to text file
- Sorts alphabetically
"""

import requests

API_URL = "https://anapioficeandfire.com/api/houses"

MOCK_HOUSES = [
    {"name": "House Stark of Winterfell", "region": "The North"},
    {"name": "House Lannister of Casterly Rock", "region": "The Westerlands"},
    {"name": "House Baratheon of Storm's End", "region": "The Stormlands"},
    {"name": "House Arryn of the Eyrie", "region": "The Vale"},
    {"name": "House Greyjoy of Pyke", "region": "The Iron Islands"},
]

def fetch_houses(page=1, page_size=5):
    """Fetch limited houses from the API (falls back to mock data if unavailable)."""
    try:
        params = {"page": page, "pageSize": page_size}
        response = requests.get(API_URL, params=params, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[Warning] API unavailable ({e}). Using mock data.")
        return MOCK_HOUSES[:page_size]

def extract_house_info(houses):
    """Extract name and region from each house."""
    house_list = []
    for house in houses:
        name = house.get("name", "Unknown")
        region = house.get("region", "Unknown Region")
        house_list.append((name, region))
    return house_list

def sort_houses(house_list):
    """Sort houses alphabetically by name."""
    return sorted(house_list, key=lambda x: x[0])

def save_to_file(house_list, filename="houses.txt"):
    """Write house data to a text file."""
    with open(filename, "w") as f:
        f.write("Houses of Ice and Fire\n")
        f.write("=" * 40 + "\n")
        for name, region in house_list:
            f.write(f"House: {name} | Region: {region}\n")
    print(f"Data saved to '{filename}'")

def main():
    print("Fetching houses from API...")
    houses = fetch_houses(page_size=5)  # Using only 5 records

    house_list = extract_house_info(houses)
    sorted_houses = sort_houses(house_list)

    print("\nSorted Houses:")
    for name, region in sorted_houses:
        print(f"  {name} — {region}")

    save_to_file(sorted_houses)

if __name__ == "__main__":
    main()
