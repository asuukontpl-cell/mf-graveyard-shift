"""make.fun entry: a one-line pitch for an original game idea.

The program writes exactly one pitch line to <output dir>/entry.txt and
nothing else. The line is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The pitch: a named game, a hook, and one concrete moment of play in a
single line of at most 140 characters.
"""

import os

TEXT = "GRAVEYARD SHIFT: night guard at a cemetery where the dead only steal garden gnomes. Catch them, swap gossip, keep the lawns tidy till dawn."


def main() -> None:
    if not TEXT.strip():
        raise SystemExit("entry text must not be blank")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
