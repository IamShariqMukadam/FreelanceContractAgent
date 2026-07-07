import json, os
LOG_FILE = "data/active_learning_queue.jsonl"

def log_for_review(clause_text, risk_result):
    if risk_result["risk_level"] == "UNCERTAIN — flag for human review" or risk_result["classifier_confidence"] < 0.6:
        entry = {"clause": clause_text, "risk_result": risk_result}
        with open(LOG_FILE, "a") as f:
            f.write(json.dumps(entry) + "\n")
        return True
    return False

if __name__ == "__main__":
    from risk_scorer_v2 import score_risk
    test = "Freelancer may terminate at will."
    r = score_risk(test)
    logged = log_for_review(test, r)
    print(f"Logged: {logged}")