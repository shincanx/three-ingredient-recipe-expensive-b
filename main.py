"""Write the one-line three-ingredient recipe entry to entry.txt."""

import os

# Cabbage, butter, white miso: hard char + foaming miso-butter baste.
TEXT = "A cabbage wedge, butter, white miso: char the cut side undisturbed till almost black, baste in foaming miso butter — caramel-sweet outside, silky within."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
