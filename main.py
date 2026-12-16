"""Write the oversalted-soup rescue plan to /output/entry.txt."""

import os

TITLE = "SAVE THE OVERSALTED SOUP (20 minutes)"
STEP_1 = (
    "1. Off the heat, taste. Ladle one-third into a container; freeze it "
    "later as salty stock for grains, so nothing is wasted."
)
STEP_2 = (
    "2. Replace it with the same volume of hot unsalted water (about 750 ml "
    "for a 2.25 L pot). Add 300 g peeled potato in 2 cm chunks and 200 g "
    "unsalted peas or cabbage."
)
STEP_3 = (
    "3. Simmer 12 minutes, until the potato is tender. Mash a few chunks "
    "against the side to give the thinner broth body."
)
STEP_4 = (
    "4. Stir in 100 ml cream or coconut milk, 1 tsp sugar and juice of half "
    "a lemon. Rest 2 minutes; taste before adding herbs."
)
STEP_5 = "5. Serve over unsalted rice or with plain bread and lemon wedges."
WHY = (
    "Why it works: swapping a third of the liquid for unsalted volume cuts "
    "salt by about a third; starch, fat and acid keep it balanced, not bland."
)

ENTRY = "\n".join([TITLE, STEP_1, STEP_2, STEP_3, STEP_4, STEP_5, WHY])


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
