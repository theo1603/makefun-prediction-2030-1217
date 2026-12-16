import os

LINE = "In 2030, Grandma's robot vacuum will do the floors, but she'll still follow it with a broom, just in case."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
