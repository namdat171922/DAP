from transformers import pipeline
import re

# Khởi tạo pipeline tóm tắt
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def split_into_sections(md_text):
    """Tách văn bản markdown thành các section dựa trên tiêu đề markdown (##)."""
    pattern = r"^##\s+(.*)$"
    lines = md_text.splitlines()
    sections = []
    current_title = "Front Matter"
    current_content = []

    for line in lines:
        heading_match = re.match(pattern, line.strip())
        if heading_match:
            if current_content:
                sections.append({
                    "title": current_title,
                    "content": "\n".join(current_content).strip()
                })
            current_title = heading_match.group(1).strip()
            current_content = []
        else:
            current_content.append(line)

    if current_content:
        sections.append({
            "title": current_title,
            "content": "\n".join(current_content).strip()
        })

    return sections

def split_text(text, max_words=500):
    """Chia nội dung thành nhiều phần nhỏ (chunk) để tránh quá dài khi tóm tắt."""
    words = text.split()
    return [" ".join(words[i:i + max_words]) for i in range(0, len(words), max_words)]

def summarize_section(section_text, max_length=180, min_length=50):
    """Tóm tắt một section, cắt nhỏ nếu cần để tránh lỗi index out of range."""
    try:
        if len(section_text.split()) < min_length:
            return section_text.strip()  # Không tóm tắt đoạn quá ngắn

        chunks = split_text(section_text)
        summaries = []

        for chunk in chunks:
            if len(chunk.split()) < min_length:
                summaries.append(chunk)
                continue
            result = summarizer(chunk, max_length=max_length, min_length=min_length, do_sample=False)
            summaries.append(result[0]['summary_text'])

        return "\n".join(summaries)
    except Exception as e:
        return f"[Tóm tắt lỗi: {str(e)}]"

def summarize_markdown_sections(md_text):
    """Tóm tắt toàn bộ markdown theo từng section."""
    sections = split_into_sections(md_text)
    summarized = []

    for sec in sections:
        # Bỏ qua section không cần thiết
        title_lower = sec["title"].lower()
        if any(skip in title_lower for skip in ["references", "figures", "tables"]):
            continue

        summary = summarize_section(sec['content'])
        summarized.append(f"## {sec['title']}\n\n{summary}\n")

    return "\n".join(summarized)
