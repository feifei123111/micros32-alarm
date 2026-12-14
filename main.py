import os

# Polish pass: gave the alarm a diplomat's excuse for surrendering.
LINE = (
    "I rang at seven. You negotiated in your sleep, won, and I "
    "honoured the peace treaty."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
