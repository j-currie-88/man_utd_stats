"""Debug Bruno Fernandes name extraction."""

import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/2023%E2%80%9324_Manchester_United_F.C._season"
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

squad_heading = soup.find('h2', id='Squad_statistics')
table = squad_heading.find_next('table')
rows = table.find_all('tr')

# Find Bruno Fernandes row (should be around row 10)
for i, row in enumerate(rows[2:12], start=2):
    cells = row.find_all(['td', 'th'])
    if len(cells) >= 13:
        name_cell = cells[2]
        print(f"\nRow {i}:")
        print(f"  Raw HTML: {name_cell}")
        print(f"  Text: {name_cell.get_text()}")
        
        # Try different extraction methods
        links = name_cell.find_all('a')
        print(f"  Links found: {len(links)}")
        for j, link in enumerate(links):
            print(f"    Link {j}: {link.get_text()}")
