import pandas as pd

df = pd.read_csv("data/cuad/clauses_flat.csv")

RISK_CATEGORIES = {
    "IP Assignment": ["Ip Ownership Assignment"],
    "Indemnification": ["Uncapped Liability", "Cap On Liability", "Liquidated Damages"],
    "Auto-Renewal": ["Renewal Term", "Post-Termination Services"],
    "Non-Compete": ["Non-Compete", "Exclusivity"],
    "Termination": ["Termination For Convenience"],
    "Payment": ["Revenue/Profit Sharing", "Price Restrictions"]
}

redflag_rows = []
for risk_label, categories in RISK_CATEGORIES.items():
    subset = df[df.category.isin(categories)]
    for _, row in subset.iterrows():
        redflag_rows.append({
            "risk_label": risk_label,
            "cuad_category": row.category,
            "clause_text": row.clause
        })

redflag_df = pd.DataFrame(redflag_rows)
redflag_df.to_csv("data/redflags/redflag_library.csv", index=False)
print(f"Built red-flag library: {len(redflag_df)} clauses across {redflag_df.risk_label.nunique()} risk types")