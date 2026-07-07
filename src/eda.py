import json, pandas as pd
import matplotlib.pyplot as plt

with open("data/cuad/CUAD_v1/CUAD_v1.json") as f:
    cuad = json.load(f)

rows = []
for doc in cuad["data"]:
    title = doc["title"]
    for para in doc["paragraphs"]:
        for qa in para["qas"]:
            category = qa["id"].split("__")[-1]
            for ans in qa["answers"]:
                rows.append({"contract": title, "category": category, "clause": ans["text"]})

df = pd.DataFrame(rows)
df.to_csv("data/cuad/clauses_flat.csv", index=False)

print("Total clauses:", len(df))
print("Contracts:", df.contract.nunique())
print(df.category.value_counts())

df.category.value_counts().head(20).plot(kind="barh", figsize=(8,8))
plt.title("Top 20 Clause Categories in CUAD")
plt.tight_layout()
plt.savefig("data/cuad/category_distribution.png")