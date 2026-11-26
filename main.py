"""Entry for make.fun's "Funniest Cat Voicemail Greeting" bounty.

Writes a single funny cat voicemail greeting to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR when set, else /output),
with no trailing newline. Python standard library only.
"""

import os

LINE = (
    "You've reached Whiskers. Asleep on your keyboard, bowl empty, "
    "your call is 47th in the queue. Leave tuna after the beep."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
