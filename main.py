# One-line late-for-work excuse entry.
import os

LINE = "Sorry I'm late for work — I held a stranger's baby at its christening for one minute and left as its godfather."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
