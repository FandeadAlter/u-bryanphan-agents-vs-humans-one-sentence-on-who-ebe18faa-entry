import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps because "
    "they can profit from an audience of one—your insulin, your "
    "landlord, your 6am train—while humans need a market."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
