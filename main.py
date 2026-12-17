"""Write the excuse a worker texts a boss after oversleeping to /output/entry.txt."""

import os

ENTRY = "Boss, my phone charged all night on a cable plugged into nothing—no alarm, just shame. I'm coming now and staying two hours late."


def main(output_path="/output/entry.txt"):
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
