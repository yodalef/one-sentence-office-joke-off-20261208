# The One-Sentence Office Joke-Off
# An office-life joke in exactly one sentence under 200 characters.
# The printer does nothing and cannot be replaced: seniority by tenure alone.
# One sentence, one joke: the office's most senior employee is a printer.
import os

TEXT = "Our printer has been out of toner for a week, so it is now the most senior employee: it does nothing and nobody can replace it."
LIMIT = 199

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
