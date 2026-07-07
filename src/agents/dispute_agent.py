import os, json
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from groq import Groq
client = Groq(api_key=os.environ["GROQ_API_KEY"])

def compile_dispute(contract_text, emails, payments, deliverables):
    prompt = f"""Compile a structured dispute evidence file for a freelancer.
Contract: {contract_text[:500]}
Emails: {emails}
Payments: {payments}
Deliverables: {deliverables}

Output a timeline reconstruction and a 3-sentence dispute summary."""
    resp = client.chat.completions.create(model="llama-3.3-70b-versatile", max_tokens=400,
        messages=[{"role":"user","content":prompt}])
    result = resp.choices[0].message.content.strip()
    return result

if __name__ == "__main__":
    result = compile_dispute(
        "Freelance contract for web design, $2000, due June 1",
        ["Client requested extra pages June 5", "Freelancer flagged scope creep June 6"],
        ["$1000 paid May 1", "$1000 unpaid"],
        ["Homepage delivered", "Checkout page delivered, unpaid"]
    )
    print(result)