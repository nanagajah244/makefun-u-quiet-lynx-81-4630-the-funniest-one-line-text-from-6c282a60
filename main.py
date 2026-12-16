import os

LINE = "btw found the hair tie from march under the fridge. put it in your left shoe so you feel included. check before work"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
