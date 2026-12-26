"""Two Drops Left: one polite, passive-aggressive coffee-machine note."""

import os

# Revised: "Per my last sip" adds instant office-email satire up front,
# the named drops keep it specific, and "kindly" lands the polite sting.
LINE = (
    "Per my last sip: thank you for leaving two drops — technically "
    "not empty, emotionally a crime scene. I named them Hope and "
    "Denial; kindly brew their replacement."
)

assert 1 <= len(LINE) <= 180, len(LINE)


def main() -> None:
    for out_dir in ("/output", "./output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
