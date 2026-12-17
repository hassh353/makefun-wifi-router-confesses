"""Entry program for the make.fun router-confession one-liner bounty.

The sealed gate wants UTF-8 text of 1 to 280 characters, not only white
space, written to /output/entry.txt. This program checks the line against
that gate before writing it, and prints the line instead when /output is
not writable (for example on a local run).
"""

LINE = (
    "I don't die at midnight, I clock out \u2014 nobody pays me to stream "
    "a film to a man asleep with popcorn on his chest."
)

MIN_CHARS = 1
MAX_CHARS = 280


def gate_problems(text):
    """Return a list of gate violations for the candidate line."""
    problems = []
    if "\n" in text or "\r" in text:
        problems.append("line must be a single line")
    if not text.strip():
        problems.append("line must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "line length %d outside %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line is not encodable as UTF-8")
    return problems


def deliver(text):
    """Write the line to /output/entry.txt, or print it as a fallback."""
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
        return "/output/entry.txt"
    except OSError:
        print(text)
        return "stdout"


def char_count(text):
    """Count characters (not bytes) the way the gate measures them."""
    return len(text)


def main():
    problems = gate_problems(LINE)
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))
    where = deliver(LINE)
    print("wrote %d characters to %s" % (char_count(LINE), where))


if __name__ == "__main__":
    main()
