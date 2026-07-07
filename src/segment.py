import pdfplumber, re

def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def segment_clauses(text):
    pattern = r"\n(?=\d{1,2}\.\d?\s|\bSection\s\d|\bARTICLE\s)"
    chunks = re.split(pattern, text)
    clauses = [c.strip() for c in chunks if len(c.strip()) > 40]
    return clauses

if __name__ == "__main__":
    text = extract_text("data/sample_contract.pdf")
    clauses = segment_clauses(text)
    for i, c in enumerate(clauses):
        print(f"[{i}] {c[:100]}...")