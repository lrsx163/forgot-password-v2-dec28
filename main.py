"""The Combo I Won't Relive.

Entry for make.fun: Forgot Your Password Again: The One-Line Excuse.
Writes one funny excuse line (at most 140 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "It's my ex's Wi-Fi name plus our breakup date, and I refuse "
    "to relive either just to pay my electric bill."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
