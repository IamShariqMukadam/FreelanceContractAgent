import pandas as pd, numpy as np, os
from supabase import create_client

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])
df = pd.read_csv("data/cuad/clauses_flat.csv")
embeddings = np.load("data/cuad/clause_embeddings.npy")

records = []
for i, row in df.iterrows():
    records.append({"contract_title": row.contract, "category": row.category,
                     "clause_text": row.clause, "embedding": embeddings[i].tolist()})
    if len(records) == 500:
        supabase.table("clause_vectors").insert(records).execute()
        records = []
if records:
    supabase.table("clause_vectors").insert(records).execute()
print("Done.")