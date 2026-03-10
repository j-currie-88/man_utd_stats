#!/usr/bin/env python3
"""Example usage of the Manchester United squad statistics scraper."""

import subprocess
import sys

def main():
    print("Manchester United Squad Statistics Analyzer - Examples\n")
    print("=" * 60)
    
    examples = [
        ("Default (20+ appearances)", "python scraper.py"),
        ("Custom threshold (15+ appearances)", "python scraper.py 15"),
        ("Custom threshold with output dir", "python scraper.py 25 ./output"),
    ]
    
    for desc, cmd in examples:
        print(f"\n{desc}:")
        print(f"  Command: {cmd}")
    
    print("\n" + "=" * 60)
    print("\nGenerated CSV files will contain:")
    print("  - player: Player name")
    print("  - starts: Number of starts")
    print("  - subs: Number of substitute appearances")
    print("  - total_apps: Total appearances (starts + subs)")
    print("  - goals: Goals scored")
    
    print("\nTo analyze the data, you can:")
    print("  1. Open CSV files in Excel/Google Sheets")
    print("  2. Use pandas in Python:")
    print("     import pandas as pd")
    print("     df = pd.read_csv('man_utd_2023-24.csv')")
    print("     print(df.sort_values('total_apps', ascending=False))")

if __name__ == '__main__':
    main()
