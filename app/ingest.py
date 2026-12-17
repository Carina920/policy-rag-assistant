"""Ingest policy documents: load, chunk by section, tag with access role."""
import re
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Chunk:
    text: str
    source: str
    section: str
    role: str  # "employee" or "hr"

def chunk_markdown(path: Path, role: str, max_chars: int = 1200) -> list[Chunk]:
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"\n(?=#{1,3} )", text)
    chunks = []
    for part in parts:
        part = part.strip()
        if len(part) < 80:
            continue
        title = part.splitlines()[0].lstrip("# ").strip()
        for i in range(0, len(part), max_chars):
            chunks.append(Chunk(part[i:i+max_chars], path.name, title, role))
    return chunks

def load_corpus(data_dir: Path) -> list[Chunk]:
    chunks = []
    chunks += chunk_markdown(data_dir / "employee-handbook.md", "employee")
    chunks += chunk_markdown(data_dir / "hr-internal-policies.md", "hr")
    return chunks

if __name__ == "__main__":
    corpus = load_corpus(Path(__file__).parent.parent / "data")
    print(f"{len(corpus)} chunks")
    from collections import Counter
    print(Counter(c.role for c in corpus))
    for c in corpus[:3]:
        print("-", c.section, len(c.text))
