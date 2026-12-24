"""Write the entry text: one five-minute high-protein snack bowl."""

import os
from pathlib import Path

# Every ingredient earns its place: eggs + tuna + yogurt stack the protein,
# chili crisp and cucumber keep it from tasting like a gym chore.
ENTRY = (
    "Sizzling tuna-egg bowl: microwave 2 eggs + a can of tuna 2 min, fold "
    "over hot rice, crown with Greek yogurt, chili crisp, cucumber and "
    "sesame - ~45g protein, no pan."
)

# Bounty cap is 180 characters; fail loudly rather than submit over-length.
assert len(ENTRY) <= 180, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
