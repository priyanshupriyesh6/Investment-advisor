# Simple Investment Advisor Web App

This is a lightweight Flask wrapper around the investment advisor logic.

Quick start (Windows PowerShell):

```powershell
cd "c:\Users\priya\OneDrive\Desktop\New folder"
python -m venv .venv
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
& ".\.venv\Scripts\python.exe" app.py
```

Endpoints:
- `GET /health` — basic health check
- `POST /plan` — accepts JSON and returns a computed investment plan

Example `POST /plan` payload:

```json
{
  "years": 5,
  "risk_profile": "Moderate",
  "details": { "method": "FixedSIP", "monthly_investment": 5000 }
}
```

Notes:
- The app uses `yfinance` for market and crypto prices. Network access required.
- This is for demonstration and educational purposes only; consult a registered advisor before making investments.
