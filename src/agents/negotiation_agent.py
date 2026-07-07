import os, json
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

def generate_counterproposal(clause_text, risk_type):
    prompt = f"""You are a freelancer's contract negotiator. This clause was flagged as {risk_type} risk:
"{clause_text}"

Write a professional counter-proposal (2-3 sentences) the freelancer can send back to the client, with brief legal rationale."""
    resp = client.chat.completions.create(model="llama-3.3-70b-versatile", max_tokens=200,
        messages=[{"role":"user","content":prompt}])
    result = resp.choices[0].message.content.strip()
    return result

if __name__ == "__main__":
    test_clause = "All intellectual property created during this engagement shall be assigned to Client in perpetuity."
    print(generate_counterproposal(test_clause, "IP Assignment"))