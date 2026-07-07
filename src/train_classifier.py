import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import joblib

df = pd.read_csv("data/cuad/clauses_flat.csv")
X = np.load("data/cuad/clause_embeddings.npy")
top_cats = df.category.value_counts().head(15).index
mask = df.category.isin(top_cats)
X, y = X[mask.values], df.category[mask]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
clf = LogisticRegression(max_iter=1000, class_weight="balanced")
clf.fit(X_train, y_train)

report = classification_report(y_test, clf.predict(X_test))
print(report)
with open("data/cuad/classifier_eval_report.txt", "w") as f:
    f.write(report)
joblib.dump(clf, "src/clause_classifier.joblib")