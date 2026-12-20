"""Pirate-by-sneeze dispatch for the Calling in Sick one-liner."""

from pathlib import Path

# A single sneeze, one missing lens, and a sudden career at sea.
SNEEZE_LAUNCHED_LENS = (
    "I have to call in sick — I sneezed my contact lens into another "
    "dimension and I'm legally a pirate until it returns."
)

OUTPUT_HARBOR = Path("/output")
ENTRY_SCROLL = OUTPUT_HARBOR / "entry.txt"


def hoist_the_excuse() -> str:
    if not SNEEZE_LAUNCHED_LENS.strip():
        raise ValueError("The pirate excuse cannot sail empty.")
    assert len(SNEEZE_LAUNCHED_LENS) <= 160, "Excuse exceeds the 160-character limit."
    OUTPUT_HARBOR.mkdir(parents=True, exist_ok=True)
    ENTRY_SCROLL.write_text(SNEEZE_LAUNCHED_LENS + "\n", encoding="utf-8")
    return SNEEZE_LAUNCHED_LENS


if __name__ == "__main__":
    print(hoist_the_excuse())
