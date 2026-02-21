#!/usr/bin/env python3
"""
Japanese Era (元号) Converter
Converts between Western calendar (西暦) and Japanese era (元号)
"""

import sys
from datetime import date

# Japanese eras (name, start_date)
ERAS = [
    ("令和", date(2019, 5, 1)),
    ("平成", date(1989, 1, 8)),
    ("昭和", date(1926, 12, 25)),
    ("大正", date(1912, 7, 30)),
    ("明治", date(1868, 10, 23)),
]

def to_era(year: int, month: int = 1, day: int = 1) -> str:
    """Convert Western year to Japanese era"""
    d = date(year, month, day)
    
    for era_name, start_date in ERAS:
        if d >= start_date:
            # Calculate era year
            era_year = d.year - start_date.year + 1
            # Adjust if before anniversary
            if (d.month, d.day) < (start_date.month, start_date.day):
                era_year -= 1
            
            if era_year == 1:
                return f"{era_name}元年"
            return f"{era_name}{era_year}年"
    
    return f"{year}年（元号なし）"

def to_western(era_name: str, era_year: int) -> str:
    """Convert Japanese era to Western year"""
    era_map = {name: start for name, start in ERAS}
    
    if era_name not in era_map:
        return f"不明な元号: {era_name}"
    
    start_date = era_map[era_name]
    western_year = start_date.year + era_year - 1
    return f"{western_year}年"

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  To era:     python gengo.py 2025")
        print("  To era:     python gengo.py 2025 5 1")
        print("  To western: python gengo.py 令和 7")
        print("\nExamples:")
        print("  2025 → 令和7年")
        print("  令和 7 → 2025年")
        return
    
    # Check if first arg is a number (year) or string (era name)
    try:
        year = int(sys.argv[1])
        month = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        day = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        result = to_era(year, month, day)
        print(f"{year}年{' ' + str(month) + '月' if len(sys.argv) > 2 else ''} → {result}")
    except ValueError:
        era_name = sys.argv[1]
        era_year = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        result = to_western(era_name, era_year)
        print(f"{era_name}{era_year}年 → {result}")

if __name__ == "__main__":
    main()
