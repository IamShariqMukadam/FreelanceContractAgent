import spacy, re, pandas as pd

nlp = spacy.load("en_core_web_lg")

def extract_entities(clause_text):
    doc = nlp(clause_text)
    entities = {"parties": [], "dates": [], "amounts": [], "orgs": []}
    for ent in doc.ents:
        if ent.label_ == "PERSON": entities["parties"].append(ent.text)
        elif ent.label_ == "DATE": entities["dates"].append(ent.text)
        elif ent.label_ == "MONEY": entities["amounts"].append(ent.text)
        elif ent.label_ == "ORG": entities["orgs"].append(ent.text)
    entities["percentages"] = re.findall(r"\d{1,3}%", clause_text)
    return entities

if __name__ == "__main__":
    df = pd.read_csv("data/cuad/clauses_flat.csv")
    df["entities"] = df["clause"].astype(str).apply(extract_entities)
    df.to_csv("data/cuad/clauses_with_entities.csv", index=False)
    print("NER extraction done:", len(df), "clauses processed")
    