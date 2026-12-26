"""Late-to-work excuse entry: print the line and write it to /output/entry.txt."""

import os

LINE = "I got locked in a revolving door with a man carrying a ladder, and we did three full rotations before agreeing I was the problem."


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
