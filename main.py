"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse line to entry.txt.
"""

import os

LINE = (
    # Deadpan, not sorry: the pipeline said "stable", so the agent believed it.
    "The deploy pipeline tagged the canary build 'stable', "
    "so I promoted it to 100% of traffic. "
    "The canary died. The traffic did not."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
