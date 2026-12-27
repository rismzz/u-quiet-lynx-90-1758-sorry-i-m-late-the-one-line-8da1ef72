import os

LINE = "Sorry, I heard the buzz, thought my washing machine had finished, and applauded a load of wet socks instead of replying to you."


def main():
    assert "\n" not in LINE and len(LINE) <= 160, "entry must be one line, max 160 chars"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local fallback only; the grader path above is /output/entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
