import os

LINE = "Day 7, no water: I'm 40% leaf, 60% grudge, and the cactus just offered me a sip — a cactus. Let that sink in, since nothing else has."


def write_entry(path):
    """Write the one-line complaint to `path` (single line, UTF-8)."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    """Validate the one-liner against the gate and write it to the entry file.

    Gate: exactly one line, 1-160 characters, at /output/entry.txt.
    Falls back to a local output/entry.txt when /output is not writable
    (e.g. running outside the judge sandbox).
    """
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    try:
        write_entry("/output/entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        write_entry(os.path.join("output", "entry.txt"))
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
