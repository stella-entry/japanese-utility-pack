#!/usr/bin/env python3
"""
Japanese Holiday Checker
Check if a date is a Japanese national holiday
"""

import sys
from datetime import date

# 2025-2026 Japanese national holidays
HOLIDAYS = {
    # 2025
    (2025, 1, 1): "元日",
    (2025, 1, 13): "成人の日",
    (2025, 2, 11): "建国記念の日",
    (2025, 2, 23): "天皇誕生日",
    (2025, 2, 24): "天皇誕生日（振替休日）",
    (2025, 3, 20): "春分の日",
    (2025, 4, 29): "昭和の日",
    (2025, 5, 3): "憲法記念日",
    (2025, 5, 4): "みどりの日",
    (2025, 5, 5): "こどもの日",
    (2025, 5, 6): "こどもの日（振替休日）",
    (2025, 7, 21): "海の日",
    (2025, 8, 11): "山の日",
    (2025, 9, 15): "敬老の日",
    (2025, 9, 23): "秋分の日",
    (2025, 10, 13): "スポーツの日",
    (2025, 11, 3): "文化の日",
    (2025, 11, 23): "勤労感謝の日",
    (2025, 11, 24): "勤労感謝の日（振替休日）",
    (2025, 12, 31): "大晦日（銀行休業日）",
    
    # 2026
    (2026, 1, 1): "元日",
    (2026, 1, 12): "成人の日",
    (2026, 2, 11): "建国記念の日",
    (2026, 2, 23): "天皇誕生日",
    (2026, 3, 20): "春分の日",
    (2026, 4, 29): "昭和の日",
    (2026, 5, 3): "憲法記念日",
    (2026, 5, 4): "みどりの日",
    (2026, 5, 5): "こどもの日",
    (2026, 5, 6): "こどもの日（振替休日）",
    (2026, 7, 20): "海の日",
    (2026, 8, 11): "山の日",
    (2026, 9, 21): "敬老の日",
    (2026, 9, 23): "秋分の日",
    (2026, 10, 12): "スポーツの日",
    (2026, 11, 3): "文化の日",
    (2026, 11, 23): "勤労感謝の日",
}

def is_holiday(year: int, month: int, day: int) -> tuple:
    """Check if date is a holiday. Returns (is_holiday, holiday_name)"""
    key = (year, month, day)
    if key in HOLIDAYS:
        return True, HOLIDAYS[key]
    return False, None

def get_next_holiday(year: int, month: int, day: int) -> tuple:
    """Find the next holiday from given date"""
    d = date(year, month, day)
    
    # Get all holidays after this date
    future_holidays = []
    for (y, m, d_day), name in HOLIDAYS.items():
        h_date = date(y, m, d_day)
        if h_date > d:
            future_holidays.append((h_date, name))
    
    if future_holidays:
        future_holidays.sort()
        return future_holidays[0]
    return None, None

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Check holiday:     python holiday.py 2025 1 1")
        print("  Next holiday:      python holiday.py --next 2025 2 1")
        print("\nExamples:")
        print("  2025-01-01 → ✅ 元日")
        print("  2025-01-02 → ❌ 平日")
        return
    
    if sys.argv[1] == "--next":
        year = int(sys.argv[2])
        month = int(sys.argv[3])
        day = int(sys.argv[4]) if len(sys.argv) > 4 else 1
        
        next_date, name = get_next_holiday(year, month, day)
        if next_date:
            print(f"Next holiday: {next_date.year}-{next_date.month:02d}-{next_date.day:02d} ({name})")
        else:
            print("No upcoming holidays found")
    else:
        year = int(sys.argv[1])
        month = int(sys.argv[2])
        day = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        
        is_hol, name = is_holiday(year, month, day)
        d = date(year, month, day)
        
        if is_hol:
            print(f"✅ {d.strftime('%Y-%m-%d')} は祝日です: {name}")
        else:
            print(f"❌ {d.strftime('%Y-%m-%d')} は平日です")

if __name__ == "__main__":
    main()
