# Three-ingredient recipe entry: writes the entry text to /output/entry.txt.
import os

TEXT = "Cold rice, eggs, soy sauce: crisp the rice in a ripping-hot pan, pour soy round the edge so it caramelises, fold in soft egg — smoky, glossy, wok hei."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
