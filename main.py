import os

LINE = (
    "Snooze five. Confession: I've been 20 minutes fast all year, "
    "and you just spent it. Your 9:00 meeting now starts in 41 minutes."
)


def check(line):
    assert "\n" not in line
    assert 1 <= len(line) <= 139
    assert line.strip()
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
