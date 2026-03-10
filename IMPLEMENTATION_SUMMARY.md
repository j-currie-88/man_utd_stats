# Manchester United Squad Statistics Analyzer - Implementation Summary

## ✅ Completed Tasks

### Task 1: Project Structure ✓
- Created `config.py` with season URLs (2021-22 through 2025-26)
- Set default threshold of 20 appearances
- Organized project in `~/man_utd_stats/` directory

### Task 2: Wikipedia Scraper ✓
- Built `fetch_page()` function with User-Agent header to avoid blocking
- Implemented HTML parsing with BeautifulSoup
- Located "Squad statistics" table by heading ID
- Handled network errors gracefully

### Task 3: Data Parser ✓
- Created `parse_apps()` function to extract starts and subs from "X(Y)" format
- Handles edge cases: no subs, zero appearances, missing data
- Correctly parses goals column

### Task 4: Player Filtering ✓
- Implemented `filter_players()` to apply appearance threshold
- Filters out players below threshold (default: 20)
- Maintains all relevant data fields

### Task 5: CSV Export ✓
- Created `export_to_csv()` function
- Generates files named `man_utd_YYYY-YY.csv`
- Includes headers: player, starts, subs, total_apps, goals
- UTF-8 encoding for international characters

### Task 6: Multi-Season Processing ✓
- Processes all configured seasons in sequence
- Skips seasons with missing/incomplete data
- Provides summary of successful vs failed seasons
- Handles 2024-25 and 2025-26 gracefully (incomplete seasons)

### Task 7: Documentation & Reusability ✓
- Created comprehensive README.md
- Added docstrings to all functions
- Implemented command-line arguments for threshold and output directory
- Created `requirements.txt` for easy dependency installation
- Added `examples.py` showing usage patterns

## 📊 Results

Successfully generated CSV files for 3 complete seasons:
- **2021-22**: 20 players with 20+ appearances
- **2022-23**: 21 players with 20+ appearances  
- **2023-24**: 18 players with 20+ appearances

## 🔧 Key Features

1. **Robust Name Extraction**: Handles player names with captain markers, flags, and special characters
2. **Flexible Threshold**: Command-line argument allows custom appearance thresholds
3. **Error Handling**: Gracefully skips incomplete seasons without crashing
4. **Reusable Design**: Easy to add new seasons by updating config.py

## 📝 Usage Examples

```bash
# Default (20+ appearances)
python scraper.py

# Custom threshold
python scraper.py 15

# Custom threshold and output directory
python scraper.py 25 ./output
```

## 🎯 Data Quality

The scraper correctly extracts:
- ✅ Player names (including special characters like é, ö, ñ)
- ✅ Starts vs substitute appearances
- ✅ Total appearances across all competitions
- ✅ Goals scored
- ✅ Handles captain markers and other annotations

## 🚀 Future Enhancements

To add new seasons, simply update `config.py`:
```python
SEASON_URLS = {
    # ... existing seasons ...
    "2026-27": "https://en.wikipedia.org/wiki/2026–27_Manchester_United_F.C._season",
}
```

## 📦 Project Files

- `scraper.py` - Main scraper script (150 lines)
- `config.py` - Season configuration
- `README.md` - User documentation
- `requirements.txt` - Python dependencies
- `examples.py` - Usage examples
- `man_utd_YYYY-YY.csv` - Generated data files

## ✨ Implementation Highlights

- **Minimal code**: Focused on essential functionality only
- **Clean structure**: Separate functions for each responsibility
- **User-friendly**: Clear output messages and error handling
- **Maintainable**: Well-documented and easy to extend
