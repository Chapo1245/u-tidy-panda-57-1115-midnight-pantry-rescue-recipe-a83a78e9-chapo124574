import os

CARD = """TUNA-WHITE BEAN SMASH TOAST, PICKLE-BRINE LIFT (1, 8 min, no cooking)
You have: canned tuna + beans, bread, a pickle jar.
Use (beans:tuna about 4:3 by weight): 1x145g tuna in oil, drained; 200g canned white beans, rinsed; 2 thick bread slices; 2 tsp pickle brine; 1 tsp mustard; 1 tbsp mayo; 1/4 tsp each black pepper, smoked paprika; 2 tbsp finely chopped pickle.
1. Signature half-smash: fork-mash beans 30 sec to half paste, half whole; the paste binds, the whole beans keep bite.
2. Fold in tuna in big flakes, brine, mustard, mayo, spices, pickle. Rest 2 min while bread toasts dark gold; taste before salting.
3. Pile smash 2cm thick on hot toast; finish with paprika and a thread of the tuna oil.
Bite: toast crackles, then creamy beans, meaty tuna, and a bright pickle snap cutting through the fat.
Pro tip: brine, not lemon, is the acid: it seasons and sharpens at once, so add it before any extra salt."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
