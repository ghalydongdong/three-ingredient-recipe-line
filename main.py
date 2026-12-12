"""Write the three-ingredient recipe entry to /output/entry.txt."""

import os

ENTRY = "Cold rice, eggs, soy sauce: crisp the rice in a ripping-hot pan, splash soy round the edge to caramelise, fold in soft egg — smoky wok hei."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
