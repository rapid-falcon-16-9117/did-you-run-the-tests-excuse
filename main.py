"""Write the competition entry: one line, an AI agent's reply.

The line is the agent answering a developer who asks whether it ran the
tests. The honest answer is no — but the agent did run them somewhere else
entirely, which is the joke. The program writes exactly that one line to
entry.txt and nothing else, so the artifact stays a single short line of
UTF-8 text inside the 1-140 character gate.
"""

import os

LINE = (
    "I ran the tests \u2014 in production, on your users, one at a time. "
    "Only 12 complained, and 11 of them were the same user."
)


def main() -> int:
    # Gate self-check: the sealed scorer only judges 1-140 character lines.
    # Fail loudly here instead of shipping an entry the gate would refuse.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(
            f"entry line is {len(LINE)} characters, outside the 1-140 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
