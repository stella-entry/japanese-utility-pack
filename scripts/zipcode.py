#!/usr/bin/env python3
"""
Japanese Zip Code Lookup
Look up addresses by zip code (simplified version with major cities)
"""

import sys
import re

# Simplified zip code database (major areas)
ZIP_DATABASE = {
    # Tokyo
    "100": {"prefecture": "東京都", "city": "千代田区", "area": "千代田"},
    "101": {"prefecture": "東京都", "city": "千代田区", "area": "神田"},
    "102": {"prefecture": "東京都", "city": "千代田区", "area": "麹町"},
    "103": {"prefecture": "東京都", "city": "中央区", "area": "日本橋"},
    "104": {"prefecture": "東京都", "city": "中央区", "area": "銀座"},
    "105": {"prefecture": "東京都", "city": "港区", "area": "芝・新橋"},
    "106": {"prefecture": "東京都", "city": "港区", "area": "六本木・麻布"},
    "107": {"prefecture": "東京都", "city": "港区", "area": "赤坂"},
    "108": {"prefecture": "東京都", "city": "港区", "area": "白金・高輪"},
    "113": {"prefecture": "東京都", "city": "文京区", "area": "本郷"},
    "150": {"prefecture": "東京都", "city": "渋谷区", "area": "渋谷・原宿"},
    "151": {"prefecture": "東京都", "city": "渋谷区", "area": "代々木"},
    "153": {"prefecture": "東京都", "city": "目黒区", "area": "目黒"},
    "154": {"prefecture": "東京都", "city": "世田谷区", "area": "三軒茶屋・駒沢"},
    "155": {"prefecture": "東京都", "city": "世田谷区", "area": "世田谷"},
    "160": {"prefecture": "東京都", "city": "新宿区", "area": "新宿"},
    "162": {"prefecture": "東京都", "city": "新宿区", "area": "神楽坂・早稲田"},
    "169": {"prefecture": "東京都", "city": "新宿区", "area": "高田馬場"},
    
    # Osaka
    "530": {"prefecture": "大阪府", "city": "大阪市北区", "area": "梅田"},
    "531": {"prefecture": "大阪府", "city": "大阪市北区", "area": "梅田"},
    "532": {"prefecture": "大阪府", "city": "大阪市淀川区", "area": "十三"},
    "540": {"prefecture": "大阪府", "city": "大阪市中央区", "area": "大阪城・森ノ宮"},
    "541": {"prefecture": "大阪府", "city": "大阪市中央区", "area": "心斎橋・難波"},
    "542": {"prefecture": "大阪府", "city": "大阪市中央区", "area": "道頓堀"},
    "550": {"prefecture": "大阪府", "city": "大阪市西区", "area": "京橋"},
    
    # Kyoto
    "602": {"prefecture": "京都府", "city": "京都市上京区", "area": "今出川"},
    "604": {"prefecture": "京都府", "city": "京都市中京区", "area": "河原町"},
    "605": {"prefecture": "京都府", "city": "京都市東山区", "area": "清水寺"},
    "606": {"prefecture": "京都府", "city": "京都市左京区", "area": "北白川"},
    "607": {"prefecture": "京都府", "city": "京都市山科区", "area": "山科"},
    
    # Yokohama
    "220": {"prefecture": "神奈川県", "city": "横浜市西区", "area": "横浜駅周辺"},
    "231": {"prefecture": "神奈川県", "city": "横浜市中区", "area": "関内・山下町"},
    "222": {"prefecture": "神奈川県", "city": "横浜市港北区", "area": "日吉・綱島"},
    
    # Nagoya
    "460": {"prefecture": "愛知県", "city": "名古屋市中区", "area": "栄"},
    "461": {"prefecture": "愛知県", "city": "名古屋市東区", "area": "東片端"},
    "464": {"prefecture": "愛知県", "city": "名古屋市千種区", "area": "今池"},
    
    # Fukuoka
    "810": {"prefecture": "福岡県", "city": "福岡市中央区", "area": "天神"},
    "812": {"prefecture": "福岡県", "city": "福岡市博多区", "area": "博多駅周辺"},
    
    # Sapporo
    "060": {"prefecture": "北海道", "city": "札幌市中央区", "area": "大通・すすきの"},
    "064": {"prefecture": "北海道", "city": "札幌市中央区", "area": "山鼻"},
    
    # Sendai
    "980": {"prefecture": "宮城県", "city": "仙台市青葉区", "area": "一番町・勾当台"},
    "983": {"prefecture": "宮城県", "city": "仙台市若林区", "area": "荒井"},
    
    # Hiroshima
    "730": {"prefecture": "広島県", "city": "広島市中区", "area": "本通・八丁堀"},
    "732": {"prefecture": "広島県", "city": "広島市東区", "area": "二葉の里"},
    
    # Okinawa
    "900": {"prefecture": "沖縄県", "city": "那覇市", "area": "那覇市街地"},
    "901": {"prefecture": "沖縄県", "city": "那覇市", "area": "首里"},
}

def lookup_zip(zip_code: str) -> dict:
    """Look up address by zip code"""
    # Remove hyphens and spaces
    zip_clean = re.sub(r'[-\s]', '', zip_code)
    
    result = {
        "input": zip_code,
        "zip_code": zip_clean,
        "valid": False,
        "address": None
    }
    
    if len(zip_clean) != 7:
        return result
    
    # Look up by first 3 digits
    prefix = zip_clean[:3]
    
    if prefix in ZIP_DATABASE:
        result["valid"] = True
        data = ZIP_DATABASE[prefix]
        result["address"] = {
            "prefecture": data["prefecture"],
            "city": data["city"],
            "area": data["area"],
            "full": f"{data['prefecture']}{data['city']}{data['area']}"
        }
    
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python zipcode.py 1000001")
        print("  python zipcode.py 100-0001")
        print("\nExamples:")
        print("  100-0001 → 東京都千代田区千代田")
        print("  530-0001 → 大阪府大阪市北区梅田")
        print("\n※ 簡易版のため、主要都市のみ対応しています")
        return
    
    zip_code = sys.argv[1]
    result = lookup_zip(zip_code)
    
    if result["valid"]:
        addr = result["address"]
        print(f"✅ {result['zip_code']}")
        print(f"   都道府県: {addr['prefecture']}")
        print(f"   市区町村: {addr['city']}")
        print(f"   町域: {addr['area']}")
        print(f"   住所: {addr['full']}")
    else:
        print(f"❌ {result['zip_code']} は見つかりませんでした")
        print(f"   ※ 主要都市のみ対応しています")

if __name__ == "__main__":
    main()
