
from pathlib import Path

def read_faq(path):
    """Turn the FAQ file into a list of sections."""
    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():

        if line.startswith("## "):
            sections.append({"title": line[3:], "text": ""})

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections


sections = read_faq("data/faq.md")

while True:
    print("\nCollege FAQ")

    for number, section in enumerate(sections, start=1):
        print(number, section["title"])

    print("0 Exit")

    choice = input("\nEnter question number: ")

    if choice == "0":
        print("Thank you!")
        break

    if choice.isdigit() and 1 <= int(choice) <= len(sections):
        print("\nAnswer:", sections[int(choice) - 1]["text"])
    else:
        print("Invalid choice! Please try again.")