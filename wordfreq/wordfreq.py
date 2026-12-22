"""wordfreq: print the N most frequent words in a text file."""
import argparse
import re
import sys
from collections import Counter

WORD = re.compile(r"[^\W_]+")  # runs of letters/digits (Unicode-aware)


def count_words(text: str) -> Counter[str]:
    """Count words case-insensitively."""
    return Counter(word.lower() for word in WORD.findall(text))


def top_n(counts: Counter[str], n: int) -> list[tuple[str, int]]:
    """Most frequent first; ties broken alphabetically (deterministic)."""
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def positive_int(text: str) -> int:
    value = int(text)  # ValueError becomes a clean argparse message
    if value < 1:
        raise argparse.ArgumentTypeError(f"{text!r} must be at least 1")
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 text file to analyse")
    parser.add_argument("n", nargs="?", type=positive_int, default=10,
                        help="number of words to show (default 10)")
    args = parser.parse_args(argv)
    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"cannot read file: {e.strerror}", file=sys.stderr)
        return 1
    counts = count_words(text)
    print(f"{len(counts)} distinct words")
    for word, c in top_n(counts, args.n):
        print(f"{c:>8}  {word}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
