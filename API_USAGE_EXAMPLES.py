"""
Signals API - Python Usage Examples
Shows COMPLETE signal details for weekly monitoring
"""

import requests
from datetime import datetime, timedelta
import json

# API Configuration
BASE_URL = "http://127.0.0.1:8004"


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


def get_company_signals_by_business_id(business_id, start_time=None, end_time=None):
    """Get all signals for a specific company using business_id"""
    url = f"{BASE_URL}/api/customer/signals/company/by-business-id"
    params = {"business_id": business_id}
    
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


# ============================================
# EXAMPLE 4: COMPANY SIGNALS BY BUSINESS ID (Test)
# ============================================
print("\n" + "=" * 80)
print("EXAMPLE 4: COMPANY SIGNALS BY BUSINESS ID")
print("=" * 80)
# Note: Replace 'YOUR_BUSINESS_ID' with a valid ID when data is available
# This test will likely return 404 or empty until data is populated
result = get_company_signals_by_business_id("29126256")

# EXPECTED OUTPUT for Business ID 29126256 (IQM Finland Oy):
# Company URL: https://meetiqm.com
#
# Key Signals Expected:
# 1. LinkedIn Company Post (~2025-10-23): "New chairwoman and member" (Category: Personnel Changes)
# 2. Google Post (~2025-10-22): "Claudia Nemat appointed chairwoman" (Category: Personnel Changes)
# 3. LinkedIn Company Post (~2025-09-17): "Series B fundraise announced" (Category: Funding)
# 4. LinkedIn Company Post (~2025-09-11): "Raised largest Series B" (Category: Funding)

if result:
    print(f"\nCompany: {result.get('company_url')}")
    print(f"Business ID: {result.get('business_id')}")
    print(f"Time Range: {result.get('start_time')} to {result.get('end_time')}")
    print(f"Total signals: {result.get('total_signals')}\n")
    for i, signal in enumerate(result.get('signals', []), 1):
        print(f"Signal #{i}:")
        print(json.dumps(signal, indent=2))
        print("-" * 80)


print("\n" + "=" * 80)
print("ALL EXAMPLES COMPLETED!")
print("=" * 80)
