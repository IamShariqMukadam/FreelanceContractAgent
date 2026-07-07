from sentence_transformers import SentenceTransformer, util
import numpy as np
import ruptures as rpt  # pip install ruptures

model = SentenceTransformer("all-MiniLM-L6-v2")

def check_scope_drift(original_deliverables, new_request, threshold=0.55):
    orig_emb = model.encode([original_deliverables])
    new_emb = model.encode([new_request])
    similarity = float(util.cos_sim(orig_emb, new_emb)[0][0])

    if similarity >= threshold:
        status = "in-scope"
    elif similarity >= threshold - 0.15:
        status = "ambiguous"
    else:
        status = "out-of-scope (scope creep)"

    return {"status": status, "similarity_score": round(similarity, 3)}

def detect_scope_changepoints(request_history):
    """request_history: list of request texts over time. Flags where scope statistically shifted."""
    embeddings = model.encode(request_history)
    # Use mean embedding drift per step as 1D signal for change-point detection
    signal = np.array([np.linalg.norm(embeddings[i] - embeddings[0]) for i in range(len(embeddings))])
    algo = rpt.Pelt(model="rbf").fit(signal.reshape(-1, 1))
    changepoints = algo.predict(pen=3)
    return {"changepoints": changepoints, "drift_signal": signal.tolist()}

if __name__ == "__main__":
    original = "Design and develop a 5-page responsive website with contact form."
    new_req = "Also build a full e-commerce checkout system with payment gateway integration."
    print(check_scope_drift(original, new_req))

    history = [
        "Design homepage layout",
        "Add contact form",
        "Add e-commerce checkout",
        "Add payment gateway",
        "Add inventory management system"
    ]
    print(detect_scope_changepoints(history))