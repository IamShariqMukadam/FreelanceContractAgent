from agents.review_agent import review_contract
from agents.negotiation_agent import generate_counterproposal
import json

results = review_contract("data/sample_contract.pdf")
for r in results:
    if r["risk"]["risk_level"] in ("High", "UNCERTAIN — flag for human review"):
        r["counterproposal"] = generate_counterproposal(r["clause"], r["risk"]["matched_risk_type"])

with open("data/negotiation_briefing.json", "w") as f:
    json.dump(results, f, indent=2)
print(f"Processed {len(results)} clauses. High-risk items got counter-proposals.")
print("Saved: data/negotiation_briefing.json")
