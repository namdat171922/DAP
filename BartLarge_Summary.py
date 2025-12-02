import fitz  # PyMuPDF
import re
from transformers import BartTokenizer, BartForConditionalGeneration

# Load BART model
model_name = 'facebook/bart-large-cnn'
tokenizer = BartTokenizer.from_pretrained(model_name)
model = BartForConditionalGeneration.from_pretrained(model_name)

# Section headers to detect
SECTION_PATTERNS = [
    r'^abstract\b',
    r'^introduction\b',
    r'^related work\b',
    r'^background\b',
    r'^method(?:s|ology)?\b',
    r'^experiment(?:s)?\b',
    r'^results?\b',
    r'^discussion\b',
    r'^conclusion\b',
    r'^future work\b',
    r'^references\b'
]
SECTION_REGEX = re.compile('|'.join(SECTION_PATTERNS), re.IGNORECASE)

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    return full_text

def split_into_sections(text):
    lines = text.split('\n')
    sections = []
    current_title = "Front Matter"
    current_content = []

    for line in lines:
        clean_line = line.strip()
        if SECTION_REGEX.match(clean_line.lower()):
            if current_content:
                sections.append({
                    "title": current_title.strip().title(),
                    "content": ' '.join(current_content).strip()
                })
            current_title = clean_line
            current_content = []
        else:
            current_content.append(line.strip())

    if current_content:
        sections.append({
            "title": current_title.strip().title(),
            "content": ' '.join(current_content).strip()
        })

    return sections

def generate_summary(text, max_length=150, min_length=50):
    if not text.strip():
        return ""
    inputs = tokenizer([text], max_length=1024, return_tensors='pt', truncation=True)
    summary_ids = model.generate(
        inputs['input_ids'],
        num_beams=4,
        length_penalty=2.0,
        max_length=max_length,
        min_length=min_length,
        early_stopping=True
    )
    return tokenizer.decode(summary_ids[0], skip_special_tokens=True)

if __name__ == "__main__":
    import sys
    import os

    if len(sys.argv) < 2:
        print("Usage: python BartLarge_Summary.py <pdf_path>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    base_name = os.path.splitext(os.path.basename(pdf_path))[0]
    output_path = os.path.join(os.path.dirname(pdf_path), f"{base_name}_bart_summary.md")

    print(f"Extracting and summarizing sections from: {pdf_path}")
    text = extract_text_from_pdf(pdf_path)
    sections = split_into_sections(text)

    with open(output_path, "w", encoding="utf-8") as f:
        for sec in sections:
            title = sec["title"]
            content = sec["content"]

            if any(skip in title.lower() for skip in ["references", "figures", "tables"]):
                continue

            print(f"Summarizing: {title}")
            summary = generate_summary(content)

            # Format: markdown section with single-line summary
            one_line_summary = summary.replace("\n", " ").strip()
            f.write(f"## {title}\n\n{one_line_summary}\n\n")

    print(f"✅ Saved markdown summary to: {output_path}")
