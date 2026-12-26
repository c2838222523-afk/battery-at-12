"""v1: generic first draft."""
import os

LINE = "Sorry, I am tired and need to rest now, so I am shutting down at 12 percent."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
