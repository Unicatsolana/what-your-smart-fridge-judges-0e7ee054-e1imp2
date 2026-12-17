import os

LINE = (
    "Fourth 2 AM opening, same leftovers glowing back at the same stare: "
    "nothing changed in nine minutes — I checked, I'm the fridge."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
