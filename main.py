"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem
to /output/entry.txt (via MAKEFUN_OUTPUT_DIR).
"""

import os

ENTRY = (
    "Error 504: the Wi-Fi died mid-call, so your boss spent 40 minutes "
    "talking to your frozen face."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
