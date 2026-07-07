from sentence_transformers import SentenceTransformer
import pandas as pd, numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")
df = pd.read_csv("data/cuad/clauses_flat.csv").dropna(subset=["clause"])
df.to_csv("data/cuad/clauses_flat.csv", index=False)

embeddings = model.encode(df["clause"].tolist(), show_progress_bar=True, batch_size=64)
np.save("data/cuad/clause_embeddings.npy", embeddings)
print("Saved:", embeddings.shape)