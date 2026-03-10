"""Manchester United squad statistics scraper from Wikipedia."""

import re
import csv
import sys
import requests
from bs4 import BeautifulSoup
from config import SEASON_URLS, DEFAULT_THRESHOLD


def fetch_page(url):
    """Fetch HTML content from URL."""
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None


def parse_apps(apps_text):
    """Parse appearance text 'X(Y)' to extract starts and subs."""
    if not apps_text or apps_text == '—':
        return 0, 0
    
    match = re.match(r'(\d+)\((\d+)\)', apps_text.strip())
    if match:
        return int(match.group(1)), int(match.group(2))
    
    # Handle cases with only starts (no subs)
    if apps_text.strip().isdigit():
        return int(apps_text.strip()), 0
    
    return 0, 0


def extract_squad_stats(html):
    """Extract squad statistics from Wikipedia HTML."""
    soup = BeautifulSoup(html, 'html.parser')
    
    # Find the Squad statistics heading
    squad_heading = soup.find('h2', id='Squad_statistics')
    if not squad_heading:
        # Try finding by text
        for heading in soup.find_all(['h2', 'h3']):
            if 'Squad statistics' in heading.get_text():
                squad_heading = heading
                break
    
    if not squad_heading:
        return None
    
    # Find the table after the heading
    table = squad_heading.find_next('table')
    if not table:
        return None
    
    rows = table.find_all('tr')
    if len(rows) < 3:
        return None
    
    # Find Total Apps column by looking at a sample data row
    # Total Apps is always the second-to-last column before Discipline columns
    # Try to find it by checking the pattern
    sample_row = rows[2]
    sample_cells = sample_row.find_all(['td', 'th'])
    
    # Work backwards from the end
    # Last 2-3 cells are usually discipline (yellow/red cards)
    # Before that are Total Goals and Total Apps
    total_apps_col = len(sample_cells) - 4  # -4 = before Goals, Yellow, Red
    total_goals_col = len(sample_cells) - 3  # -3 = before Yellow, Red
    
    players = []
    
    # Skip first 2 rows (header and sub-header)
    for row in rows[2:]:
        cells = row.find_all(['td', 'th'])
        
        # Need at least enough cells
        if len(cells) < 10:
            continue
        
        # Extract player name (column 2)
        name_cell = cells[2]
        
        name_links = name_cell.find_all('a')
        player_name = None
        
        if name_links:
            # Filter out flag links and captain markers
            for link in name_links:
                link_text = link.get_text(strip=True)
                # Skip empty links (flags) and single letter links (captain markers)
                if link_text and len(link_text) > 1:
                    player_name = link_text
                    break
        
        if not player_name:
            # Fallback to text extraction
            player_name = name_cell.get_text(strip=True)
            # Remove captain marker if present
            player_name = player_name.replace('(c)', '').strip()
        
        if not player_name:
            continue
        
        try:
            # Use relative indexing from the end
            total_apps_col_idx = len(cells) - 4
            total_goals_col_idx = len(cells) - 3
            
            total_apps_text = cells[total_apps_col_idx].get_text(strip=True)
            total_goals_text = cells[total_goals_col_idx].get_text(strip=True)
            
            starts, subs = parse_apps(total_apps_text)
            total_apps = starts + subs
            
            # Parse goals
            goals = 0
            if total_goals_text and total_goals_text.isdigit():
                goals = int(total_goals_text)
            
            if total_apps > 0:
                players.append({
                    'player': player_name,
                    'starts': starts,
                    'subs': subs,
                    'total_apps': total_apps,
                    'goals': goals
                })
        except (IndexError, ValueError) as e:
            continue
    
    return players


def filter_players(players, threshold):
    """Filter players by appearance threshold."""
    return [p for p in players if p['total_apps'] >= threshold]


def export_to_csv(players, season, output_dir='.'):
    """Export player data to CSV file."""
    filename = f"{output_dir}/man_utd_{season}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['player', 'starts', 'subs', 'total_apps', 'goals'])
        writer.writeheader()
        writer.writerows(players)
    
    return filename


def process_season(season, url, threshold, output_dir='.'):
    """Process a single season."""
    print(f"\nProcessing {season}...")
    
    html = fetch_page(url)
    if not html:
        print(f"  ✗ Failed to fetch page")
        return False
    
    players = extract_squad_stats(html)
    if not players:
        print(f"  ✗ No squad statistics found")
        return False
    
    filtered = filter_players(players, threshold)
    if not filtered:
        print(f"  ✗ No players with {threshold}+ appearances")
        return False
    
    filename = export_to_csv(filtered, season, output_dir)
    print(f"  ✓ Exported {len(filtered)} players to {filename}")
    return True


def main():
    """Main execution function."""
    threshold = DEFAULT_THRESHOLD
    output_dir = '.'
    
    # Parse command line arguments
    if len(sys.argv) > 1:
        try:
            threshold = int(sys.argv[1])
        except ValueError:
            print(f"Invalid threshold: {sys.argv[1]}")
            sys.exit(1)
    
    if len(sys.argv) > 2:
        output_dir = sys.argv[2]
    
    print(f"Manchester United Squad Statistics Scraper")
    print(f"Threshold: {threshold}+ appearances")
    print(f"Output directory: {output_dir}")
    print("=" * 50)
    
    successful = 0
    failed = 0
    
    for season, url in SEASON_URLS.items():
        if process_season(season, url, threshold, output_dir):
            successful += 1
        else:
            failed += 1
    
    print("\n" + "=" * 50)
    print(f"Summary: {successful} successful, {failed} failed")


if __name__ == '__main__':
    main()
