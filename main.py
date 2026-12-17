import os

LINE = "It works on my machine because my machine is the only one that still believes in me — yours keeps asking for the dependencies I swore I committed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
