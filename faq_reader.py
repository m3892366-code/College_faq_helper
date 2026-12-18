
from pathlib import Path

def read_faq(path):
    """Read the FAQ file and return its sections."""
    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():

        if line.startswith("## "):
            sections.append({
                "title": line[3:],
                "text": ""
            })

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections
