"""Debug script to check Wikipedia page structure."""

import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/2023%E2%80%9324_Manchester_United_F.C._season"
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

# Find the Squad statistics heading
squad_heading = soup.find('h2', id='Squad_statistics')
if squad_heading:
    print("Found Squad statistics heading")
    
    # Find next table
    table = squad_heading.find_next('table')
    if table:
        print(f"\nFound table")
        rows = table.find_all('tr')
        print(f"Total rows: {len(rows)}")
        
        # Check header row
        header_row = rows[0]
        header_cells = header_row.find_all(['th', 'td'])
        print(f"\nHeader row ({len(header_cells)} cells):")
        for i, cell in enumerate(header_cells):
            print(f"  [{i}] {cell.get_text(strip=True)}")
        
        # Check a sample data row (row 1 - first player)
        if len(rows) > 1:
            data_row = rows[1]
            data_cells = data_row.find_all(['td', 'th'])
            print(f"\nFirst data row ({len(data_cells)} cells):")
            for i, cell in enumerate(data_cells):
                text = cell.get_text(strip=True)
                print(f"  [{i}] {text[:50]}")
        
        # Check another row to see pattern
        if len(rows) > 10:
            data_row = rows[10]
            data_cells = data_row.find_all(['td', 'th'])
            print(f"\nRow 10 ({len(data_cells)} cells):")
            for i, cell in enumerate(data_cells):
                text = cell.get_text(strip=True)
                print(f"  [{i}] {text[:50]}")
