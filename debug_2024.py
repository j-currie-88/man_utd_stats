"""Deep dive into 2024-25 table structure."""

import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/2024%E2%80%9325_Manchester_United_F.C._season"
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

squad_heading = soup.find('h2', id='Squad_statistics')
table = squad_heading.find_next('table')
rows = table.find_all('tr')

print(f"Total rows: {len(rows)}")
print("\n" + "="*80)
print("HEADER ROWS:")
print("="*80)

# Check first few rows
for i in range(min(3, len(rows))):
    cells = rows[i].find_all(['th', 'td'])
    print(f"\nRow {i} ({len(cells)} cells):")
    for j, cell in enumerate(cells):
        print(f"  [{j}] {cell.get_text(strip=True)[:50]}")

print("\n" + "="*80)
print("SAMPLE DATA ROWS:")
print("="*80)

# Check a few data rows
for i in range(3, min(8, len(rows))):
    cells = rows[i].find_all(['th', 'td'])
    print(f"\nRow {i} ({len(cells)} cells):")
    for j, cell in enumerate(cells):
        text = cell.get_text(strip=True)
        print(f"  [{j}] {text[:50]}")
