---
name: japanese-utility-pack
description: Japanese utility tools for date conversion, phone formatting, zip code lookup, and holiday checking. Use when working with Japanese dates (元号 conversion), validating Japanese phone numbers, looking up addresses by zip code, or checking Japanese national holidays.
---

# Japanese Utility Pack

A collection of simple utilities for working with Japanese-specific data.

## Tools

### 1. 元号変換 (Gengo Converter)
Convert between Western calendar and Japanese era names.

```bash
# Western → Era
python scripts/gengo.py 2025
# Output: 2025年 → 令和7年

# Era → Western
python scripts/gengo.py 令和 7
# Output: 令和7年 → 2025年
```

**Supported eras:** 令和, 平成, 昭和, 大正, 明治

---

### 2. 祝日チェッカー (Holiday Checker)
Check if a date is a Japanese national holiday.

```bash
# Check holiday
python scripts/holiday.py 2025 1 1
# Output: ✅ 2025-01-01 は祝日です: 元日

# Find next holiday
python scripts/holiday.py --next 2025 2 1
# Output: Next holiday: 2025-02-11 (建国記念の日)
```

**Coverage:** 2025-2026 national holidays

---

### 3. 電話番号フォーマット (Phone Formatter)
Format and validate Japanese phone numbers.

```bash
python scripts/phone.py 09012345678
# Output: ✅ 有効
#         種別: 携帯電話
#         変換: 090-1234-5678

python scripts/phone.py 0312345678
# Output: ✅ 有効
#         種別: 固定電話
#         変換: 03-1234-5678
```

**Supported types:**
- 携帯電話 (070/080/090)
- 固定電話 (03/06/etc.)
- IP電話 (050)
- フリーダイヤル (0120/0800)

---

### 4. 郵便番号検索 (Zip Code Lookup)
Look up addresses by zip code (major cities only).

```bash
python scripts/zipcode.py 100-0001
# Output: ✅ 1000001
#         都道府県: 東京都
#         市区町村: 千代田区
#         町域: 千代田
#         住所: 東京都千代田区千代田
```

**Coverage:** Major cities (Tokyo, Osaka, Kyoto, Yokohama, Nagoya, Fukuoka, Sapporo, Sendai, Hiroshima, Okinawa)

---

## Use Cases

- Converting dates for Japanese documents
- Validating phone numbers in Japanese systems
- Quick zip code lookups without API calls
- Planning around Japanese holidays

## Limitations

- Zip code database is simplified (major areas only)
- Holiday data is limited to 2025-2026
- For complete zip code data, use external APIs like https://zipcloud.ibsnet.co.jp

## Resources

### scripts/
- `gengo.py` — Japanese era converter
- `holiday.py` — Holiday checker
- `phone.py` — Phone number formatter
- `zipcode.py` — Zip code lookup
