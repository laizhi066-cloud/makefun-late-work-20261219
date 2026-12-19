# Late-to-work excuse, one line only.
import os

LINE = "Sorry I'm 40 minutes late: my alarm app updated overnight, moved the snooze button, and I spent 12 minutes negotiating with a screen."
LIMIT = 160


def main() -> None:
    if "\n" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
