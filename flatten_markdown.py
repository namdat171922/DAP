import sys

def smart_open(path):
    """Try multiple encodings to read a text file safely."""
    for enc in ("utf-8", "utf-8-sig", "ISO-8859-1", "cp1252"):
        try:
            with open(path, "r", encoding=enc) as f:
                return [line.strip() for line in f if line.strip()]
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError(f"Failed to read file: {path} – unsupported encoding.")

def join_lines_to_single_line(input_path, output_path):
    lines = smart_open(input_path)
    single_line = " ".join(lines)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(single_line + "\n")
    print(f"✅ Saved 1-line version to: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python join_lines_to_single_line.py <input_file> <output_file>")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]
    join_lines_to_single_line(input_path, output_path)
