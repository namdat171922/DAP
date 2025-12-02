import sys
from bert_score import score

def smart_open(path):
    for enc in ("utf-8", "utf-8-sig", "ISO-8859-1", "cp1252"):
        try:
            with open(path, "r", encoding=enc) as f:
                return [line.strip() for line in f if line.strip()]
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError(f"Failed to read file: {path} unsupported encoding.")

if len(sys.argv) != 3:
    print("Usage: python Cal_Bartscore.py <prediction_file> <reference_file>")
    sys.exit(1)

pred_path = sys.argv[1]
ref_path = sys.argv[2]

cands = smart_open(pred_path)
refs = smart_open(ref_path)

if len(cands) != len(refs):
    print(f"Error: Number of predictions ({len(cands)}) and references ({len(refs)}) do not match.")
    sys.exit(1)

P, R, F1 = score(cands, refs, lang="en", verbose=True)
print(f"Precision: {P.mean().item():.4f}")
print(f"Recall:    {R.mean().item():.4f}")
print(f"F1:        {F1.mean().item():.4f}")
