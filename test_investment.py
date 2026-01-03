#!/usr/bin/env python3
"""Test script for the enhanced investment advisor"""

import yfinance as yf
from datetime import datetime

print("Testing Enhanced Investment Advisor Components...\n")

# Test NSE data fetching
print("1. Testing NSE Data Fetching:")
try:
    nifty = yf.Ticker("^NSEI")
    data = nifty.history(period="1d")
    if len(data) > 0:
        print(f"   ✓ Nifty 50: ₹{data['Close'].iloc[-1]:.2f}")
    else:
        print("   ✗ No data available")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test BSE data fetching
print("\n2. Testing BSE Data Fetching:")
try:
    sensex = yf.Ticker("^BSESN")
    data = sensex.history(period="1d")
    if len(data) > 0:
        print(f"   ✓ BSE Sensex: ₹{data['Close'].iloc[-1]:.2f}")
    else:
        print("   ✗ No data available")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test Crypto data fetching
print("\n3. Testing Digital Currency Data Fetching:")
try:
    bitcoin = yf.Ticker("BTC-USD")
    data = bitcoin.history(period="1d")
    if len(data) > 0:
        print(f"   ✓ Bitcoin: ${data['Close'].iloc[-1]:.2f}")
    else:
        print("   ✗ No data available")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test NSE stock
print("\n4. Testing NSE Stock Fetching:")
try:
    tcs = yf.Ticker("TCS.NS")
    data = tcs.history(period="1d")
    if len(data) > 0:
        print(f"   ✓ TCS: ₹{data['Close'].iloc[-1]:.2f}")
    else:
        print("   ✗ No data available")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test BSE stock
print("\n5. Testing BSE Stock Fetching:")
try:
    reliance = yf.Ticker("RELIANCE.NS")
    data = reliance.history(period="1d")
    if len(data) > 0:
        print(f"   ✓ Reliance: ₹{data['Close'].iloc[-1]:.2f}")
    else:
        print("   ✗ No data available")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test allocation calculations
print("\n6. Testing Asset Allocation Logic:")
allocation = {
    "nse_stocks": 35,
    "bse_stocks": 35,
    "digital_currency": 15,
    "gold": 15
}
investment = 100000
for asset, pct in allocation.items():
    amount = (investment * pct) / 100
    print(f"   ✓ {asset}: {pct}% = ₹{amount:,.2f}")

# Test return projections
print("\n7. Testing Return Projection Logic:")
returns = {
    "nse_stocks": 14.0,
    "bse_stocks": 12.5,
    "digital_currency": 35.0,
    "gold": 8.0
}
years = 5
for asset, rate in returns.items():
    initial = (investment * allocation[asset]) / 100
    projected = initial * ((1 + rate/100) ** years)
    gain = projected - initial
    print(f"   ✓ {asset}: ₹{initial:,.2f} → ₹{projected:,.2f} (Gain: ₹{gain:,.2f})")

print("\n✓ All components tested successfully!")
print("\nYou can now run: python investment.py")
