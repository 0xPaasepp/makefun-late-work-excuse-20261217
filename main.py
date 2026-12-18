import os

LINE = (
    "Sorry I'm late — my cat sat on my keys for twenty minutes like "
    "she was guarding the crown jewels, and in this house, she outranks me."
)


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
