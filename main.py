#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan.

Writes a short seven-day desk-break plan for office workers to
/output/entry.txt: one routine a day, five minutes or less, no equipment.
Deterministic: the same text is written on every run.
"""

import os
from pathlib import Path

PLAN = """Seven-Day Desk-Break Plan: 5 minutes a day, no equipment, at your desk. Move slowly; stop if it hurts.

Day 1 - Neck & shoulders, 10:30: chin tucks x5 (hold 3s); shoulder rolls x5 each way; ear-to-shoulder stretch 15s per side; 3 slow breaths.
Day 2 - Eyes, after lunch: look 20 feet away for 20s, x3; slow blinks x10; palms over closed eyes 20s; 3 slow breaths.
Day 3 - Back, 15:00: seated twist 15s per side; chest opener, hands behind back, 15s; stand, reach arms up 10s; 3 slow breaths.
Day 4 - Hands & wrists, before typing: prayer stretch 15s; reverse prayer 15s; fist-spread x10; wrist circles x5 each way; 3 slow breaths.
Day 5 - Hips & legs, 15:30: march in place 30s; calf raises x10; seated knee lifts x5 per leg; 3 slow breaths.
Day 6 - Posture, 09:30: sit tall, feet flat, 30s; shoulder-blade squeezes x10 (hold 3s); chin tucks x5; 3 slow breaths.
Day 7 - Breathing, end of day: box breathing, in 4s, hold 4s, out 4s, hold 4s, x4 rounds; slow neck rolls x3 each way; shoulders down.
"""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(PLAN, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"Wrote {target} ({len(PLAN)} characters)")


if __name__ == "__main__":
    main()
