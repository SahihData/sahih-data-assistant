import re
from pathlib import Path

def split_long(text, max_words=150):
    sentences = re.split(r"(?<=\.)\s+", text)
    pieces, current = [], []
    for s in sentences:
        if current and len(" ".join(current + [s]).split()) > max_words:
            pieces.append(" ".join(current))
            current = current[-1:]
        current.append(s)
    if current:
        pieces.append(" ".join(current))
    return pieces

def load_chunks(folder="docs"):
    chunks = []
    for path in sorted(Path(folder).glob("**/*.md")):
        source = str(path.relative_to(folder))
        heading, lines = "Intro", []
        for line in path.read_text(encoding="utf-8").splitlines() + ["# end"]:
            if line.startswith("#"):
                text = "\n".join(lines).strip()
                if text:
                    for piece in split_long(text):
                        chunks.append({"source": source, "heading": heading, "text": piece})
                heading, lines = line.lstrip("#").strip(), []
            else:
                lines.append(line)
    return chunks

if __name__ == "__main__":
    chunks = load_chunks()
    print(len(chunks), "chunks")
    for c in chunks[:3]:
        print(c["source"], "|", c["heading"])
