LINE = """SAVE THE OVERSALTED SOUP (20 minutes)
1. Off the heat, taste. Ladle one-third into a container; freeze it later as salty stock for grains, so nothing is wasted.
2. Replace it with the same volume of hot unsalted water (about 750 ml for a 2.25 L pot). Add 300 g peeled potato in 2 cm chunks and 200 g unsalted peas or cabbage.
3. Simmer 12 minutes, until the potato is tender. Mash a few chunks against the side to give the thinner broth body.
4. Stir in 100 ml cream or coconut milk, 1 tsp sugar and juice of half a lemon. Rest 2 minutes; taste before adding herbs.
5. Serve over unsalted rice or with plain bread and lemon wedges.
Why it works: swapping a third of the liquid for unsalted volume cuts salt by about a third; starch, fat and acid keep it balanced, not bland."""

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
