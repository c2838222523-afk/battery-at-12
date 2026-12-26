"""v2: replaced generic tired-battery monologue with a specific owner,
a concrete prior offense (filming the cat past the 20% warning), an
imminent consequence (6 p.m. boarding pass), and a short final landing
(Gate 14) so the battery sounds smug and the last words do the work.
Verified locally: 134/140 characters, single-line output to /output/entry.txt.
"""
import os

LINE = (
    "You ignored my 20% warning to film your cat, so at 12% I'm dying "
    "before your 6 p.m. boarding pass loads. Charge me or walk to Gate 14."
)

assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE and "\r" not in LINE
assert LINE.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
