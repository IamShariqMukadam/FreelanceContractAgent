import joblib, numpy as np, pandas as pd, torch, os, json
from sentence_transformers import SentenceTransformer, util
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from peft import PeftModel
from groq import Groq

embed_model = SentenceTransformer("all-MiniLM-L6-v2")
redflag_df = pd.read_csv("data/redflags/redflag_library.csv")
redflag_embeddings = embed_model.encode(redflag_df["clause_text"].tolist())

base_tok = AutoTokenizer.from_pretrained("law-ai/InLegalBERT")
base_model = AutoModelForSequenceClassification.from_pretrained("law-ai/InLegalBERT", num_labels=15)
lora_model = PeftModel.from_pretrained(base_model, "src/legalbert_lora_clause_classifier/legalbert_lora_clause_classifier")
lora_model.eval()

client = Groq(api_key=os.environ["GROQ_API_KEY"])

def signal_similarity(clause_text):
    emb = embed_model.encode([clause_text])
    sims = util.cos_sim(emb, redflag_embeddings)[0].numpy()
    idx = np.argmax(sims)
    return float(sims[idx]), redflag_df.iloc[idx]["risk_label"]

def signal_classifier_confidence(clause_text):
    inputs = base_tok(clause_text, return_tensors="pt", truncation=True, max_length=256)
    with torch.no_grad():
        logits = lora_model(**inputs).logits
    probs = torch.softmax(logits, dim=-1)
    return float(probs.max())

def signal_llm_judge(clause_text):
    prompt = f"""Rate the risk level of this freelance contract clause for the freelancer.
Clause: "{clause_text}"
Reply with ONLY one word: High, Medium, or Low."""
    resp = client.chat.completions.create(model="llama-3.3-70b-versatile", max_tokens=10,
        messages=[{"role":"user","content":prompt}])
    text = resp.choices[0].message.content.strip().lower()
    return {"high": 1.0, "medium": 0.5, "low": 0.0}.get(text, 0.5)

def score_risk(clause_text, sim_threshold=0.65, agreement_threshold=0.3):
    sim_score, matched_risk = signal_similarity(clause_text)
    clf_confidence = signal_classifier_confidence(clause_text)
    llm_score = signal_llm_judge(clause_text)
    sim_risk = min(sim_score / sim_threshold, 1.0) if sim_score > 0 else 0.0

    signals = [sim_risk, llm_score]
    ensemble_score = np.mean(signals)
    disagreement = np.std(signals)

    if disagreement > agreement_threshold or clf_confidence < 0.5:
        risk_level = "UNCERTAIN — flag for human review"
    elif ensemble_score >= 0.66:
        risk_level = "High"
    elif ensemble_score >= 0.33:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {"risk_level": risk_level, "ensemble_score": float(round(ensemble_score,3)),
        "signal_similarity": float(round(sim_risk,3)), "signal_llm_judge": float(round(llm_score,3)),
        "classifier_confidence": float(round(clf_confidence,3)), "disagreement": float(round(disagreement,3)),
        "matched_risk_type": matched_risk}

if __name__ == "__main__":
    test = "All intellectual property created during this engagement, including pre-existing IP, shall be assigned to Client in perpetuity."
    print(json.dumps(score_risk(test), indent=2))