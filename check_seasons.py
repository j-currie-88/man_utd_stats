"""Check why recent seasons have no data."""

import requests
from bs4 import BeautifulSoup
import re

headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}

seasons = {
    "2024-25": "https://en.wikipedia.org/wiki/2024%E2%80%9325_Manchester_United_F.C._season",
    "2025-26": "https://en.wikipedia.org/wiki/2025%E2%80%9326_Manchester_United_F.C._season",
}

for season, url in seasons.items():
    print(f"\n{'='*60}")
    print(f"Checking {season}...")
    print(f"{'='*60}")
    
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        squad_heading = soup.find('h2', id='Squad_statistics')
        
        if squad_heading:
            table = squad_heading.find_next('table')
            if table:
                rows = table.find_all('tr')
                
                # Show top 5 players by appearances
                players_data = []
                
                for row in rows[2:]:
                    cells = row.find_all(['td', 'th'])
                    if len(cells) >= 13:
                        # Get name
                        name_cell = cells[2]
                        name_links = name_cell.find_all('a')
                        player_name = None
                        for link in name_links:
                            link_text = link.get_text(strip=True)
                            if link_text and len(link_text) > 1:
                                player_name = link_text
                                break
                        
                        if not player_name:
                            continue
                        
                        # Get total apps
                        total_apps_text = cells[11].get_text(strip=True)
                        match = re.match(r'(\d+)\((\d+)\)', total_apps_text)
                        if match:
                            starts = int(match.group(1))
                            subs = int(match.group(2))
                            total = starts + subs
                        elif total_apps_text.isdigit():
                            total = int(total_apps_text)
                        else:
                            total = 0
                        
                        if total > 0:
                            players_data.append((player_name, total))
                
                # Sort by appearances and show top 5
                players_data.sort(key=lambda x: x[1], reverse=True)
                print(f"\nTop 5 players by appearances:")
                for i, (name, apps) in enumerate(players_data[:5], 1):
                    print(f"  {i}. {name}: {apps} appearances")
                
                max_apps = players_data[0][1] if players_data else 0
                print(f"\nHighest appearances: {max_apps}")
                print(f"Season status: {'In progress' if max_apps < 38 else 'Complete'}")
    else:
        print(f"✗ Failed to fetch page")
