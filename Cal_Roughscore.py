import sys
from evaluate import load

def smart_open(path):
    for enc in ("utf-8", "utf-8-sig", "ISO-8859-1", "cp1252"):
        try:
            with open(path, "r", encoding=enc) as f:
                return [line.strip() for line in f if line.strip()]
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError(f"Failed to read file: {path} – unsupported encoding.")

if len(sys.argv) != 3:
    print("Usage: python Cal_RougeScore.py <prediction_file> <reference_file>")
    sys.exit(1)

pred_path = sys.argv[1]
ref_path = sys.argv[2]

preds = smart_open(pred_path)
refs = smart_open(ref_path)

if len(preds) != len(refs):
    print(f"Error: Number of predictions ({len(preds)}) and references ({len(refs)}) do not match.")
    sys.exit(1)

rouge = load("rouge")
results = rouge.compute(predictions=preds, references=refs)

print("\n📊 ROUGE Scores:")
print(f"ROUGE-1 (unigram):       {results['rouge1']:.4f}")
print(f"ROUGE-2 (bigram):        {results['rouge2']:.4f}")
print(f"ROUGE-L (longest match): {results['rougeL']:.4f}")
