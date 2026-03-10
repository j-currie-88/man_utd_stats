# Manchester United Squad Statistics Analyzer

Extract and analyze Manchester United squad statistics from Wikipedia season pages.

## Features

- Scrapes squad statistics from Wikipedia season pages
- Extracts starts, substitute appearances, total appearances, and goals
- Filters players by appearance threshold (default: 20+)
- Exports data to CSV files (one per season)
- Handles missing data gracefully

## Requirements

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install requests beautifulsoup4
```

## Usage

### Basic usage (default threshold of 20 appearances):

```bash
python scraper.py
```

### Custom threshold:

```bash
python scraper.py 15
```

### Custom threshold and output directory:

```bash
python scraper.py 25 ./output
```

## Output

CSV files are generated with the following format:
- Filename: `man_utd_YYYY-YY.csv`
- Columns: `player`, `starts`, `subs`, `total_apps`, `goals`

Example output:
```csv
player,starts,subs,total_apps,goals
Bruno Fernandes,35,0,35,10
Marcus Rashford,26,7,33,17
```

## Adding New Seasons

To add new seasons, edit `config.py` and add entries to the `SEASON_URLS` dictionary:

```python
SEASON_URLS = {
    # ... existing seasons ...
    "2026-27": "https://en.wikipedia.org/wiki/2026%E2%80%9327_Manchester_United_F.C._season",
}
```

## Configuration

Edit `config.py` to:
- Add/remove seasons
- Change default appearance threshold

## Data Source

Data is scraped from Wikipedia Manchester United F.C. season pages:
- https://en.wikipedia.org/wiki/YYYY–YY_Manchester_United_F.C._season

## Notes

- The script skips seasons where data is unavailable or incomplete
- Players with 0 appearances are excluded
- Appearance format: "X(Y)" where X = starts, Y = substitute appearances
