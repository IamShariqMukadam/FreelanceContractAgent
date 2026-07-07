import os, json
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

def client_agent_response(clause_text, freelancer_proposal, round_num):
    prompt = f"""You are the CLIENT in a contract negotiation. Original clause: "{clause_text}"
Freelancer proposed: "{freelancer_proposal}"
This is round {round_num}. Respond as a client would — either push back with a reason, or accept if the ask is reasonable. Keep it to 2 sentences."""
    resp = client.chat.completions.create(model="llama-3.3-70b-versatile", max_tokens=100,
        messages=[{"role":"user","content":prompt}])
    return resp.choices[0].message.content.strip()

def freelancer_agent_response(clause_text, client_pushback, round_num):
    prompt = f"""You are the FREELANCER's negotiation agent. Original clause: "{clause_text}"
Client responded: "{client_pushback}"
This is round {round_num}. Either refine your counter-proposal or hold firm with justification. Keep it to 2 sentences."""
    resp = client.chat.completions.create(model="llama-3.3-70b-versatile", max_tokens=100,
        messages=[{"role":"user","content":prompt}])
    return resp.choices[0].message.content.strip()

def negotiate(clause_text, initial_proposal, max_rounds=3):
    transcript = [{"round": 0, "speaker": "freelancer_agent", "text": initial_proposal}]
    proposal = initial_proposal
    for i in range(1, max_rounds + 1):
        client_reply = client_agent_response(clause_text, proposal, i)
        transcript.append({"round": i, "speaker": "client_agent", "text": client_reply})
        if "accept" in client_reply.lower() or "agree" in client_reply.lower():
            break
        proposal = freelancer_agent_response(clause_text, client_reply, i)
        transcript.append({"round": i, "speaker": "freelancer_agent", "text": proposal})
    return {"final_position": proposal, "transcript": transcript}

if __name__ == "__main__":
    clause = "All intellectual property created during this engagement shall be assigned to Client in perpetuity."
    initial = "We propose IP transfers only upon full payment, with freelancer retaining pre-existing IP."
    result = negotiate(clause, initial)
    print(json.dumps(result, indent=2))