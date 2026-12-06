import os

ENTRY = "We regret to announce a further delay, as our NPCs have learned to read the patch notes and have unanimously refused to work under these conditions."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
