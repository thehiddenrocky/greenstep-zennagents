"""
Signals API - Python Usage Examples
Shows COMPLETE signal details for weekly monitoring
"""

import requests
from datetime import datetime, timedelta
import json

# API Configuration
BASE_URL = "https://lead-enricher-api.onrender.com"


def get_daily_signals(start_time, end_time):
    """Get all signals within a date range"""
    url = f"{BASE_URL}/api/customer/signals/daily"
    params = {
        "start_time": start_time,
        "end_time": end_time
    }
    try:
        response = requests.get(url, params=params, timeout=60)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"ERROR: {e}")
        return None


# ============================================
# EXAMPLE 1: LAST WEEK SIGNALS (7 days)
# ============================================
print("\n" + "=" * 80)
print("EXAMPLE 1: LAST WEEK SIGNALS (7 days)")
print("=" * 80)
end = datetime.now()
start = end - timedelta(days=7)
result = get_daily_signals(
    start_time=start.strftime("%Y-%m-%dT00:00:00Z"),
    end_time=end.strftime("%Y-%m-%dT23:59:59Z")
)
if result:
    print(f"\nTotal signals: {result['total_signals']}\n")
    for i, signal in enumerate(result['signals'], 1):
        print(f"Signal #{i}:")
        print(json.dumps(signal, indent=2))
        print("-" * 80)


def get_company_signals(company_url, start_time=None, end_time=None):
    """Get all signals for a specific company (default: last 6 months)"""
    url = f"{BASE_URL}/api/customer/signals/company"
    params = {"company_url": company_url}
    
    if start_time:
        params["start_time"] = start_time
    if end_time:
        params["end_time"] = end_time
    
    try:
        response = requests.get(url, params=params, timeout=60)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"ERROR: {e}")
        return None


# ============================================
# EXAMPLE 2: LAST 2 WEEKS SIGNALS (14 days)
# ============================================
print("\n" + "=" * 80)
print("EXAMPLE 2: LAST 2 WEEKS SIGNALS (14 days)")
print("=" * 80)
end = datetime.now()
start = end - timedelta(days=14)
result = get_daily_signals(
    start_time=start.strftime("%Y-%m-%dT00:00:00Z"),
    end_time=end.strftime("%Y-%m-%dT23:59:59Z")
)
if result:
    print(f"\nTotal signals: {result['total_signals']}\n")
    for i, signal in enumerate(result['signals'], 1):
        print(f"Signal #{i}:")
        print(json.dumps(signal, indent=2))
        print("-" * 80)


# ============================================
# EXAMPLE 3: COMPANY-SPECIFIC SIGNALS (Last 6 Months - Default)
# ============================================
print("\n" + "=" * 80)
print("EXAMPLE 3: COMPANY RESEARCH - Saab (Last 6 Months)")
print("=" * 80)
result = get_company_signals("https://saab.com")
if result:
    print(f"\nCompany: {result['company_url']}")
    print(f"Time Range: {result['start_time']} to {result['end_time']}")
    print(f"Total signals: {result['total_signals']}\n")
    for i, signal in enumerate(result['signals'], 1):
        print(f"Signal #{i}:")
        print(json.dumps(signal, indent=2))
        print("-" * 80)


print("\n" + "=" * 80)
print("ALL EXAMPLES COMPLETED!")
print("=" * 80)
