import pandas as pd, time, os
from groq import Groq
from sklearn.metrics import classification_report

client = Groq(api_key=os.environ["GROQ_API_KEY"])
df = pd.read_csv("data/cuad/clauses_flat.csv")
top_cats = df.category.value_counts().head(15).index.tolist()
sample = df[df.category.isin(top_cats)].sample(200, random_state=42)

def classify_zeroshot(clause):
    prompt = f"""Classify this contract clause into exactly one category from: {top_cats}
Clause: "{clause}"
Reply with ONLY the category name."""
    resp = client.chat.completions.create(model="llama-3.3-70b-versatile", max_tokens=20,
        messages=[{"role":"user","content":prompt}])
    return resp.choices[0].message.content.strip()

preds = []
for i, row in sample.iterrows():
    try:
        preds.append(classify_zeroshot(row.clause))
    except Exception:
        preds.append("ERROR")
    time.sleep(0.2)

sample["zeroshot_pred"] = preds
sample.to_csv("data/cuad/zeroshot_results.csv", index=False)
report = classification_report(sample.category, sample.zeroshot_pred, zero_division=0)
print(report)
with open("data/cuad/zeroshot_eval_report.txt", "w") as f:
    f.write(report)