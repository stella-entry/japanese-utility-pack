#!/usr/bin/env python3
"""
Japanese Phone Number Formatter
Format and validate Japanese phone numbers
"""

import sys
import re

def format_phone(number: str) -> dict:
    """Format and validate Japanese phone number"""
    # Remove all non-digits
    digits = re.sub(r'\D', '', number)
    
    result = {
        "input": number,
        "digits": digits,
        "valid": False,
        "formatted": None,
        "type": None
    }
    
    # Check length
    if len(digits) == 10:
        # Landline
        result["valid"] = True
        result["type"] = "固定電話"
        
        # Format based on area code
        if digits.startswith("03"):
            # Tokyo
            result["formatted"] = f"{digits[:2]}-{digits[2:6]}-{digits[6:]}"
        elif digits.startswith("06"):
            # Osaka
            result["formatted"] = f"{digits[:2]}-{digits[2:6]}-{digits[6:]}"
        elif digits.startswith("011") or digits.startswith("022") or digits.startswith("052"):
            # Major cities (Sapporo, Sendai, Nagoya)
            result["formatted"] = f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
        else:
            # Other areas
            result["formatted"] = f"{digits[:4]}-{digits[4:7]}-{digits[7:]}" if len(digits) >= 7 else digits
    
    elif len(digits) == 11:
        # Mobile or IP phone
        if digits.startswith("070") or digits.startswith("080") or digits.startswith("090"):
            result["valid"] = True
            result["type"] = "携帯電話"
            result["formatted"] = f"{digits[:3]}-{digits[3:7]}-{digits[7:]}"
        elif digits.startswith("050"):
            result["valid"] = True
            result["type"] = "IP電話"
            result["formatted"] = f"{digits[:3]}-{digits[3:7]}-{digits[7:]}"
        elif digits.startswith("0120"):
            result["valid"] = True
            result["type"] = "フリーダイヤル"
            result["formatted"] = f"{digits[:4]}-{digits[4:8]}-{digits[8:]}"
        elif digits.startswith("0800"):
            result["valid"] = True
            result["type"] = "フリーダイヤル"
            result["formatted"] = f"{digits[:4]}-{digits[4:8]}-{digits[8:]}"
    
    elif len(digits) == 5:
        # Short number (e.g., 110, 119)
        result["valid"] = True
        result["type"] = "特殊番号"
        result["formatted"] = digits
    
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python phone.py 09012345678")
        print("  python phone.py 03-1234-5678")
        print("  python phone.py '090 1234 5678'")
        print("\nExamples:")
        print("  09012345678 → 090-1234-5678 (携帯電話)")
        print("  0312345678 → 03-1234-5678 (固定電話)")
        print("  0120123456 → 0120-123-456 (フリーダイヤル)")
        return
    
    number = sys.argv[1]
    result = format_phone(number)
    
    if result["valid"]:
        print(f"✅ 有効")
        print(f"   種別: {result['type']}")
        print(f"   変換: {result['formatted']}")
    else:
        print(f"❌ 無効な電話番号")
        print(f"   入力: {result['digits']} ({len(result['digits'])}桁)")
        print(f"   ※ 日本の電話番号は10桁または11桁です")

if __name__ == "__main__":
    main()
