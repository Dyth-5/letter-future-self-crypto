import os

TEXT = (
    "Dear future me: the coin was never the lesson. Every chart you stared "
    "at at 3 a.m. was just fear wearing a green candle; the money you kept "
    "came from the boring days you bought a little, sold nothing, and went "
    "outside. When the next rocket posts arrive, remember: you do not need "
    "to catch it, you need to still be solvent and sane when it lands."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
