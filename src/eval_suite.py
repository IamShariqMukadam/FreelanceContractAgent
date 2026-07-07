import json, pandas as pd

def full_eval_report():
    report = {}
    with open("data/cuad/classifier_eval_report.txt") as f:
        report["logreg_baseline"] = f.read()
    # LoRA report was printed inline in Colab — paste text manually or re-save it
    with open("data/cuad/zeroshot_eval_report.txt") as f:
        report["zeroshot_llm_baseline"] = f.read()
    with open("data/active_learning_queue.jsonl") as f:
        report["low_confidence_count"] = sum(1 for _ in f)
    with open("data/eval_summary.json", "w") as f:
        json.dump(report, f, indent=2)
    print("Eval summary saved.")

if __name__ == "__main__":
    full_eval_report()