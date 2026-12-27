import os

# One-line late-reply excuse: a small kitchen disaster stole both hands.
LINE = "Sorry — the rice cooker boiled over, so I was fanning the smoke alarm with a tea towel like it owed me money."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
