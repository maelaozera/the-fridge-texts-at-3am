import os

TEXT = (
    "3am check-in: i saw the shredded-cheese handfuls. "
    "i won't tell if you finally evict the yogurt from october."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
# Final polish: keep the fridge voice dry, slightly needy, and sharply observant about the midnight kitchen.
