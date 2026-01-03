import json
from investment import compute_investment_plan

plan = compute_investment_plan(3, 'MODERATE', {'method':'FIXEDSIP','monthly_investment':1000})
print(json.dumps(plan, indent=2, default=str))
