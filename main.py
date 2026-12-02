#!/usr/bin/env python3
"""Write the fried rice recipe entry to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness, no API keys.
"""

import os

ENTRY = """SMOKY CHILLI-CRISP BUTTER FRIED RICE
Rice: 2 cups cold day-old jasmine rice, clumps broken.
Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp Shaoxing wine, 1/2 tsp sugar, pinch white pepper.
Protein: 100g lap cheong (or bacon), diced.
Veg: 1/2 cup peas, 2 spring onions, sliced.
Egg: 2, beaten. Aromatics: 3 garlic cloves, sliced; 1 tbsp chilli crisp; 1 tbsp butter.
1. Wok on high 2 min till smoking. Fry sausage in 1 tbsp oil 2 min till crisp; push aside.
2. Egg in, scramble 30 sec into ribbons; set aside.
3. Butter, garlic, chilli crisp 30 sec till the oil turns red-gold.
4. Rice in, press flat, fry 2 min untouched for wok hei, toss 1 min.
5. Sauce drizzled round the hot wok edge; toss 1 min. Fold in egg, peas, onion; 30 sec. Finish with 1 tsp sesame oil. Serve.
Vary: kimchi + tofu instead of sausage; or top with a fried egg + extra chilli crisp.
Tips: 1) Day-old cold rice only. 2) Wok screaming hot, never crowded. 3) Sauce on the wok edge, not the rice."""

OUTPUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def main():
    for path in OUTPUT_PATHS:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            with open(path, encoding="utf-8") as f:
                written = f.read()
            assert written == ENTRY, "written entry does not match"
            print(f"wrote {path} ({len(ENTRY)} characters)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry to any output path")


if __name__ == "__main__":
    main()
