
from flask import Flask, render_template, request
from pathlib import Path
import re

from faq_reader import read_faq

app = Flask(__name__)

# Read FAQ data
faq_path = Path(__file__).parent / "data" / "faq.md"
sections = read_faq(faq_path)


def find_answer(question):
    """Find the best matching FAQ section."""

    stop_words = {
        "what", "is", "are", "the", "of", "my",
        "in", "for", "a", "an", "how", "when",
        "do", "does", "can", "i", "to", "me",
        "tell", "about", "please", "college"
    }

    words = set(re.findall(r"\b[a-z]+\b", question.lower()))
    words -= stop_words

    if not words:
        return "UNKNOWN"

    best_section = None
    best_score = 0

    for section in sections:
        title_words = set(
            re.findall(r"\b[a-z]+\b", section["title"].lower())
        )

        text_words = set(
            re.findall(r"\b[a-z]+\b", section["text"].lower())
        )

        score = (
            len(words & title_words) * 3
            + len(words & text_words)
        )

        if score > best_score:
            best_score = score
            best_section = section

    if best_section is None:
        return "UNKNOWN"

    return best_section["text"]


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    answer = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if question:
            answer = find_answer(question)

    return render_template(
        "index.html",
        question=question,
        answer=answer
    )


if __name__ == "__main__":
    app.run(debug=True)
