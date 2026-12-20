# A theatrical thermometer, a possessive couch, and one very honest sick day.
from pathlib import Path

COUCH_CUSTODY_LINE = (
    "My fever is so dramatic it just asked for a sick note too, "
    "and my couch has filed for custody of me until Monday."
)


def deliver_sick_note() -> Path:
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(COUCH_CUSTODY_LINE + "\n", encoding="utf-8")
    except OSError:
        destination = Path.cwd() / "entry.txt"
        destination.write_text(COUCH_CUSTODY_LINE + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    assert len(COUCH_CUSTODY_LINE) <= 160, "sick note outgrew its limit"
    deliver_sick_note()
