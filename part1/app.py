#!/usr/bin/env python3
"""Part 1 starter CLI (Complete the two TODOs in the code below)."""
from .constants import BANNER, HELP
from .sonnet import SONNET

title = SONNET["title"]
lines = " ".join(SONNET["lines"])
def manual_count_occurrences(title: str, lines: str, pattern: str) -> int:
    title = title.lower()
    lines = lines.lower()
    title_count = 0
    line_count = 0
    for i in range(len(title) - len(pattern) + 1):
        if title[i:i + len(pattern)] == pattern:
            title_count += 1
    for i in range(len(lines) - len(pattern) + 1):
        if lines[i:i + len(pattern)] == pattern:
            line_count += 1

    """TODO: implement naive manual scan counting overlapping occurrences.
    Requirements:
    - case-insensitive (e.g., caller will lowercase inputs)
    - no str.find, no 'in' for text search, no regex
    """
    # Starter: a placeholder returning 0 so tests fail until implemented.
    if not title or not lines or not pattern:
        return 0
    # >>> replace the following with a real manual scan <<<
    return title_count, line_count

def print_result(query: str, total: int, title_count: int, line_count: int) -> None:
    print(f"Matches for \"{query}\": {total} (title: {title_count}, lines: {line_count})")

def main() -> None:
    print(BANNER)
    while True:
        try:
            raw = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break
        if not raw:
            continue
        if raw.startswith(":"):
            if raw == ":quit":
                print("Bye.")
                break
            if raw == ":help":
                print(HELP)
                continue
            print("Unknown command. Type :help for commands.")
            continue

        # TODO: Search the SONNET title and the SONNET lines for the query given by the user.
        #  Do this in an case-insensitive way
        #  title_count reflects the number of occurrences in the title of the sonnet, and line_count those in the lines
        #  of the sonnet.
        #  Call your implementation of the function manual_count_occurrences to get the counts in the title and the
        #  lines of the sonnet.

        pattern = raw
        title_count, line_count = manual_count_occurrences(title, lines, pattern)
        total = title_count + line_count
        print_result(raw, total, title_count, line_count)

if __name__ == "__main__":
    main()
