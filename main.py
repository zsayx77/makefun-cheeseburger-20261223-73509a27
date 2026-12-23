import os

ENTRY = (
    "Toast a soft sesame bun; sear a thin salted beef patty, melt a slice "
    "of American cheese over it, stack with pickles, diced onion, ketchup "
    "and mustard, cap and serve hot."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
