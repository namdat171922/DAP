import os
from pdf_to_markdown import pdf_to_markdown
from summarizer import summarize_markdown_sections
from speak_text import speak_from_file

def main(pdf_path):
    print(f" Đang đọc và chuyển PDF sang Markdown từ: {pdf_path}")
    md_text = pdf_to_markdown(pdf_path)

    print(" Đang tóm tắt theo từng phần...")
    summary = summarize_markdown_sections(md_text)

    # Tạo tên file dựa trên tên gốc
    base_name = os.path.splitext(os.path.basename(pdf_path))[0]
    summary_path = os.path.join(os.path.dirname(pdf_path), f"{base_name}_summary.txt")
    audio_path = os.path.join(os.path.dirname(pdf_path), f"{base_name}_summary.mp3")

    # Ghi file tóm tắt
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write(summary)
    print(f" Đã ghi tóm tắt ra file: {summary_path}")

    # Đọc và xuất giọng nói
    print(" Đang tạo file giọng nói...")
    speak_from_file(summary_path, language="en", save_path=audio_path)
    print(f" Đã tạo giọng nói tại: {audio_path}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Cách dùng: python main.py <duong_dan_pdf>")
    else:
        main(sys.argv[1])
