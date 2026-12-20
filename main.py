"""Fifth-snooze alarm text.

The clock confesses it has been running fast, the sleeper
has spent the cushion, and a morning meeting is suddenly close.
"""

from pathlib import Path

SNOOZE_COUNT = 5
CUSHION_MINUTES = 20
MEETING_TIME = "9:00"
MINUTES_LEFT = 41


def alarm_text():
    opening = f"Snooze {SNOOZE_COUNT}." if SNOOZE_COUNT != 5 else "Snooze five."
    confession = f"Confession: I've been {CUSHION_MINUTES} minutes fast all year,"
    spent = "and you just spent it."
    deadline = f"Your {MEETING_TIME} meeting now starts in {MINUTES_LEFT} minutes."
    return " ".join([opening, confession, spent, deadline])


def guard(text):
    # The sealed gate accepts one non-blank line of 1 to 139 characters.
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-blank line")
    if not 1 <= len(text) <= 139:
        raise ValueError("entry length outside the gate")
    return text


def publish(text):
    guard(text)
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    publish(alarm_text())
