"""A router's confession, delivered at the worst possible scene."""

import os
from pathlib import Path

# The grudge: every movie night, the family asks whether the freeze is
# the Wi-Fi. The router finally answers by making sure that it is.
CONFESSION = (
    "I freeze at the best scene because after three hours of your family "
    "asking 'is it the Wi-Fi?' I finally make it the Wi-Fi."
)
GATE_MAX = 280


def check_line(line: str) -> str:
    """One sentence, one line, inside the 280-character gate."""
    if "\n" in line or not line.strip():
        raise ValueError("confession must be a single non-blank line")
    if len(line) > GATE_MAX:
        raise ValueError(f"confession is {len(line)} chars; gate is {GATE_MAX}")
    if "Wi-Fi" not in line or "freeze" not in line:
        raise ValueError("the router must confess to the freeze")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("the confession must land and stop")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(check_line(CONFESSION) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
