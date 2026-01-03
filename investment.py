# investment_advisor.py
import requests
import json
from datetime import datetime
import yfinance as yf

# Real-time data fetching functions for Indian market
def fetch_nse_data():
    """Fetch comprehensive NSE market data and indices."""
    try:
        nse_indices = {
            "Nifty 50": "^NSEI",
            "Nifty IT": "^CNXIT",
            "Nifty Bank": "^NSEBANK",
            "Nifty 100": "^CNX100",
            "Nifty PSU Bank": "^CNXPSE"
        }
        
        nse_stocks = {
            "Reliance": "RELIANCE.NS",
            "TCS": "TCS.NS",
            "HDFC Bank": "HDFCBANK.NS",
            "Infosys": "INFY.NS",
            "ITC": "ITC.NS"
        }
        
        data = {"indices": {}, "top_stocks": {}, "status": "live"}
        
        # Fetch indices
        for index_name, ticker in nse_indices.items():
            try:
                index = yf.Ticker(ticker)
                hist = index.history(period="1d")
                if len(hist) > 0:
                    data["indices"][index_name] = {
                        "price": round(hist['Close'].iloc[-1], 2),
                        "change": round(hist['Close'].iloc[-1] - hist['Open'].iloc[-1], 2)
                    }
            except:
                pass
        
        # Fetch top stocks
        for stock_name, ticker in nse_stocks.items():
            try:
                stock = yf.Ticker(ticker)
                hist = stock.history(period="1d")
                if len(hist) > 0:
                    data["top_stocks"][stock_name] = {
                        "price": round(hist['Close'].iloc[-1], 2),
                        "change": round((hist['Close'].iloc[-1] - hist['Open'].iloc[-1]) / hist['Open'].iloc[-1] * 100, 2)
                    }
            except:
                pass
        
        return data
    except Exception as e:
        print(f"Warning: Could not fetch NSE data: {e}")
        return {"status": "offline"}

def fetch_bse_data():
    """Fetch comprehensive BSE market data and indices."""
    try:
        bse_indices = {
            "BSE Sensex": "^BSESN",
            "BSE Mid Cap": "^BSEMID",
            "BSE Small Cap": "^BSESMALL",
            "BSE 100": "^BSE100",
            "BSE 500": "^BSE500"
        }
        
        bse_stocks = {
            "Bajaj Auto": "BAJAJAUT.BO",
            "Bharati Airtel": "BHARTIARTL.BO",
            "Asian Paints": "ASIANPAINT.BO",
            "Maruti Suzuki": "MARUTI.BO",
            "Wipro": "WIPRO.BO"
        }
        
        data = {"indices": {}, "top_stocks": {}, "status": "live"}
        
        # Fetch indices
        for index_name, ticker in bse_indices.items():
            try:
                index = yf.Ticker(ticker)
                hist = index.history(period="1d")
                if len(hist) > 0:
                    data["indices"][index_name] = {
                        "price": round(hist['Close'].iloc[-1], 2),
                        "change": round(hist['Close'].iloc[-1] - hist['Open'].iloc[-1], 2)
                    }
            except:
                pass
        
        # Fetch top stocks
        for stock_name, ticker in bse_stocks.items():
            try:
                stock = yf.Ticker(ticker)
                hist = stock.history(period="1d")
                if len(hist) > 0:
                    data["top_stocks"][stock_name] = {
                        "price": round(hist['Close'].iloc[-1], 2),
                        "change": round((hist['Close'].iloc[-1] - hist['Open'].iloc[-1]) / hist['Open'].iloc[-1] * 100, 2)
                    }
            except:
                pass
        
        return data
    except Exception as e:
        print(f"Warning: Could not fetch BSE data: {e}")
        return {"status": "offline"}

def fetch_digital_currency_data():
    """Fetch digital currency (cryptocurrency) data."""
    try:
        cryptos = {
            "Bitcoin": "BTC-USD",
            "Ethereum": "ETH-USD",
            "Ripple": "XRP-USD",
            "Cardano": "ADA-USD",
            "Polkadot": "DOT-USD"
        }
        
        data = {"cryptocurrencies": {}, "status": "live"}
        
        for crypto_name, ticker in cryptos.items():
            try:
                crypto = yf.Ticker(ticker)
                hist = crypto.history(period="1d")
                if len(hist) > 0:
                    data["cryptocurrencies"][crypto_name] = {
                        "price": round(hist['Close'].iloc[-1], 2),
                        "change_percent": round((hist['Close'].iloc[-1] - hist['Open'].iloc[-1]) / hist['Open'].iloc[-1] * 100, 2)
                    }
            except:
                pass
        
        return data
    except Exception as e:
        print(f"Warning: Could not fetch crypto data: {e}")
        return {"status": "offline"}

def get_mutual_fund_data():
    """Fetch mutual fund data from publicly available sources."""
    try:
        # This would connect to real APIs like MorningStar, AMFI, or similar
        # For now, using sample data structure
        return {
            "top_equity_funds": [
                {"name": "Axis Bluechip Fund", "return_1yr": 18.5, "category": "Large Cap"},
                {"name": "HDFC Top 100 Fund", "return_1yr": 17.2, "category": "Large Cap"},
                {"name": "ICICI Prudential Bluechip Fund", "return_1yr": 19.1, "category": "Large Cap"}
            ],
            "debt_funds": [
                {"name": "HDFC Short Term Debt Fund", "return_1yr": 6.8, "category": "Short Term"},
                {"name": "ICICI Prudential Liquid Fund", "return_1yr": 6.5, "category": "Liquid"}
            ],
            "status": "available"
        }
    except Exception as e:
        print(f"Warning: Could not fetch mutual fund data: {e}")
        return {"status": "offline"}

def get_user_input():
    """Gathers detailed investment information from the user for the Indian market."""
    print("--- Welcome to the Indian Investment Portfolio Advisor ---")
    print("\nDisclaimer: This program is for educational purposes only. Consult a SEBI-registered financial advisor for real investment decisions.\n")

    try:
        # 1. Get Investment Period (Years)
        investment_years = int(input("Enter the investment period (in years): "))

        # 2. Get Risk Profile
        risk_profile = ""
        while risk_profile not in ["CONSERVATIVE", "MODERATE", "AGGRESSIVE"]:
            risk_profile = input("Select your risk profile (Conservative, Moderate, Aggressive): ").strip().upper()
            if risk_profile not in ["CONSERVATIVE", "MODERATE", "AGGRESSIVE"]:
                print("Invalid input. Please choose from Conservative, Moderate, or Aggressive.")

        # 3. Get Investment Method
        investment_method = ""
        print("\nSelect an Investment Method:")
        print(" 1. LumpSum: A single, one-time investment.")
        print(" 2. FixedSIP: A fixed amount invested every month.")
        print(" 3. StepUpSIP: A monthly investment that increases annually by a chosen percentage.")
        
        while investment_method not in ["LUMPSUM", "FIXEDSIP", "STEPUPSIP"]:
            method_choice = input("Enter your choice (LumpSum, FixedSIP, StepUpSIP): ").strip().upper()
            if method_choice in ["LUMPSUM", "FIXEDSIP", "STEPUPSIP"]:
                investment_method = method_choice
            else:
                print("Invalid input. Please choose one of the specified methods.")

        # 4. Get Financial Details based on the chosen method
        investment_details = {'method': investment_method}
        if investment_method == "LUMPSUM":
            investment_details['amount'] = float(input("Enter the total one-time amount to invest (in ₹): "))
        elif investment_method == "FIXEDSIP":
            investment_details['monthly_investment'] = float(input("Enter the fixed monthly investment amount (in ₹): "))
        elif investment_method == "STEPUPSIP":
            investment_details['monthly_investment'] = float(input("Enter the initial monthly investment amount (in ₹): "))
            investment_details['annual_increment_percent'] = float(input("Enter the annual percentage increase for your SIP (e.g., 10 for 10%): "))

        return investment_years, risk_profile, investment_details

    except ValueError:
        print("\nInvalid input. Please enter valid numbers where required.")
        return None, None, None

def get_asset_allocation(risk_profile):
    """Returns asset allocation percentages based on risk profile (Stocks, Digital Currency, Gold)."""
    allocations = {
        "CONSERVATIVE": {
            "nse_stocks": 40,
            "bse_stocks": 30,
            "digital_currency": 5,
            "gold": 25
        },
        "MODERATE": {
            "nse_stocks": 35,
            "bse_stocks": 35,
            "digital_currency": 15,
            "gold": 15
        },
        "AGGRESSIVE": {
            "nse_stocks": 40,
            "bse_stocks": 30,
            "digital_currency": 25,
            "gold": 5
        }
    }
    return allocations.get(risk_profile, allocations["MODERATE"])

def calculate_returns_projection(allocation_amount, years, method, allocation, mf_data):
    """Calculate projected returns based on historical data."""
    # Average annual returns (conservative estimates for Indian market)
    returns_rates = {
        "nse_stocks": 14.0,
        "bse_stocks": 12.5,
        "digital_currency": 35.0,
        "gold": 8.0
    }
    
    total_projected = 0
    projections = {}
    
    for asset_type, percentage in allocation.items():
        asset_amount = (allocation_amount * percentage) / 100
        annual_rate = returns_rates.get(asset_type, 10.0)
        
        # Simple compound interest formula: A = P(1 + r/100)^n
        if method == "LUMPSUM":
            projected = asset_amount * ((1 + annual_rate/100) ** years)
        else:  # For SIP methods
            # Annuity formula for SIP
            monthly_rate = annual_rate / 100 / 12
            months = years * 12
            projected = asset_amount * (((1 + monthly_rate) ** months - 1) / monthly_rate) * (1 + monthly_rate)
        
        projections[asset_type] = {
            "allocated": asset_amount,
            "projected": projected,
            "gain": projected - (asset_amount if method == "LUMPSUM" else asset_amount * years * 12)
        }
        total_projected += projected
    
    return projections, total_projected
def compute_investment_plan(years, risk, details):
    """Compute an investment plan and return a JSON-serializable dict.

    This function runs the same logic as the CLI printer but returns
    structured data so it can be used by a web app.
    """
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    # Fetch market data
    nse_data = fetch_nse_data()
    bse_data = fetch_bse_data()
    crypto_data = fetch_digital_currency_data()
    mf_data = get_mutual_fund_data()

    # Determine allocation amount
    allocation_amount = 0
    if details['method'] == 'LUMPSUM':
        allocation_amount = details.get('amount', 0.0)
    elif details['method'] == 'FIXEDSIP':
        allocation_amount = details.get('monthly_investment', 0.0)
    elif details['method'] == 'STEPUPSIP':
        allocation_amount = details.get('monthly_investment', 0.0)

    # Asset allocation
    allocation = get_asset_allocation(risk)

    # Projections
    projections, total_projected = calculate_returns_projection(
        allocation_amount, years, details['method'], allocation, mf_data
    )

    total_invested = allocation_amount if details['method'] == 'LUMPSUM' else allocation_amount * years * 12

    result = {
        'generated_at': now,
        'horizon_years': years,
        'risk_profile': risk,
        'market_data': {
            'nse': nse_data,
            'bse': bse_data,
            'crypto': crypto_data
        },
        'investment_method': details['method'],
        'allocation_amount': allocation_amount,
        'allocation_percentages': allocation,
        'projections': projections,
        'total_invested': total_invested,
        'total_projected': total_projected,
        'estimated_gain': total_projected - total_invested
    }

    # Add recommended funds if available
    if mf_data.get('status') == 'available':
        result['recommended_funds'] = mf_data

    return result


def generate_investment_plan(years, risk, details):
    """Print a human-friendly investment plan (keeps backward compatibility)."""
    plan = compute_investment_plan(years, risk, details)

    print("\n\n--- Your Personalized Investment Plan ---")
    print(f"Investment Horizon: {plan['horizon_years']} years")
    print(f"Investor Risk Profile: {plan['risk_profile']}")
    print(f"Last Updated: {plan['generated_at']}")

    # Market summaries
    nse = plan['market_data']['nse']
    bse = plan['market_data']['bse']
    crypto = plan['market_data']['crypto']

    if nse.get('status') == 'live':
        print("\n*** NSE Summary ***")
        for k, v in nse.get('indices', {}).items():
            print(f"  {k}: ₹{v['price']:,.2f} (Change: {v['change']:+.2f})")

    if bse.get('status') == 'live':
        print("\n*** BSE Summary ***")
        for k, v in bse.get('indices', {}).items():
            print(f"  {k}: ₹{v['price']:,.2f} (Change: {v['change']:+.2f})")

    if crypto.get('status') == 'live':
        print("\n*** Crypto Summary ***")
        for k, v in crypto.get('cryptocurrencies', {}).items():
            print(f"  {k}: ${v['price']:,.2f} ({v['change_percent']:+.2f}%)")

    print("\n--- Recommended Asset Allocation ---")
    for asset, pct in plan['allocation_percentages'].items():
        amt = (plan['allocation_amount'] * pct) / 100
        print(f"{asset.replace('_', ' ').title()}: {pct}% (₹{amt:,.2f})")

    print(f"\n--- Projected Returns After {plan['horizon_years']} Years ---")
    for asset, p in plan['projections'].items():
        print(f"\n{asset.replace('_', ' ').title()}:")
        print(f"  Allocated: ₹{p['allocated']:,.2f}")
        print(f"  Projected Value: ₹{p['projected']:,.2f}")
        print(f"  Gain: ₹{p['gain']:,.2f}")

    print(f"\nTotal Invested: ₹{plan['total_invested']:,.2f}")
    print(f"Total Projected Value: ₹{plan['total_projected']:,.2f}")
    print(f"Total Estimated Gain: ₹{plan['estimated_gain']:,.2f}")


def main():
    """Main function to run the program."""
    years, risk_profile, details = get_user_input()
    
    if details:
        generate_investment_plan(years, risk_profile, details)

if __name__ == "__main__":
    main()
