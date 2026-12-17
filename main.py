"""The Cat's One-Line Resignation Letter — writes one line to /output/entry.txt."""

import os

ENTRY = (
    "Dear Management, I resign effective breakfast: the bowl was half-empty, "
    "the door was shut, and you petted the dog first. —The Cat"
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


# Entry point: write the resignation exactly as judged.
if __name__ == "__main__":
    main()
