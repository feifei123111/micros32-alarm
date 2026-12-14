import os

LINE = (
    "I did ring at seven — you negotiated with me in your sleep, "
    "won, and I respected the outcome of the talks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
