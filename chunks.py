from pathlib import Path

def load_chunks(folder="docs"):
    chunks = []
    for path in Path(folder).glob("**/*.md"):
        source = str(path.relative_to(folder))
        heading, lines = "Intro", []
        for line in path.read_text(encoding="utf-8").splitlines() + ["# end"]:
            if line.startswith("#"):
                text = "\n".join(lines).strip()
                if text:
                    chunks.append({"source": source, "heading": heading, "text": text})
                heading, lines = line.lstrip("#").strip(), []
            else:
                lines.append(line)
    return chunks

if __name__ == "__main__":
    chunks = load_chunks()
    print(len(chunks), "chunks")
    for c in chunks[:3]:
        print(c["source"], "|", c["heading"])
