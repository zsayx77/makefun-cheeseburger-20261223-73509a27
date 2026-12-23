import os

ENTRY = (
    "Toast a soft plain bun; sear thin 45g beef patty 60s/side, salt, "
    "melt American cheese glossy; top with 2 pickles, 1 tsp diced "
    "onion, ketchup, mustard; cap hot."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
