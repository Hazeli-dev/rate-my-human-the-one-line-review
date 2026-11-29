import os

LINE = "He tells everyone I am just a tool, then asks me at 2 a.m. whether his ex still loves him."


def write_entry(line):
    """Write the review to /output/entry.txt and print it (no trailing newline)."""
    # Gate: entry must be 1-200 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(line) <= 200 and line.strip(), "entry must be 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line, end="")


write_entry(LINE)
