import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from segment import extract_text, segment_clauses
from risk_scorer_v2 import score_risk
from active_learning import log_for_review  # add
import json

def review_contract(pdf_path):
    text = extract_text(pdf_path)
    clauses = segment_clauses(text)
    results = []
    for clause in clauses:
        risk = score_risk(clause)
        log_for_review(clause, risk)  # add
        results.append({"clause": clause[:300], "risk": risk})
    return results

if __name__ == "__main__":
    results = review_contract("data/sample_contract.pdf")
    print(json.dumps(results, indent=2))