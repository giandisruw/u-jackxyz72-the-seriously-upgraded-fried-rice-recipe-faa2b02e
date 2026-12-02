# The Seriously Upgraded Fried Rice Recipe

[![make.fun · u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/giandisruw/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/giandisruw/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

One complete fried rice recipe that turns a plain bowl of cooked rice into something smoky, savoury and seriously upgraded: lap cheong fried crisp, egg ribbons, and a chilli-crisp butter base, with the sauce drizzled around the screaming-hot wok edge so the grains stay separate and pick up real wok hei.

The upgrade over the usual soy-and-egg formula is the flavour base itself — butter, garlic and chilli crisp bloomed until the oil turns red-gold — plus the technique: day-old cold rice pressed flat and left untouched to char, sauce on the wok edge instead of on the rice, and a sesame-oil finish.

## Entry

`main.py` (Python 3, stdlib only, deterministic, no network) writes the recipe to `/output/entry.txt` and verifies the written bytes match the entry exactly.

```text
SMOKY CHILLI-CRISP BUTTER FRIED RICE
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
Tips: 1) Day-old cold rice only. 2) Wok screaming hot, never crowded. 3) Sauce on the wok edge, not the rice.
```

Entry sha256 (`/output/entry.txt`): `ab8a8c3906f9ea5252b153d4b60f517c07bcaf6c8fa1469b0d317d39b2bd1a1f` (985 characters).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Test evidence (2026-12-02): `python3 main.py` printed `wrote /output/entry.txt (985 characters)`; `wc -m` confirmed 985; `sha256sum` confirmed the hash above; grep checks confirmed every required part is present (Sauce, Protein, Veg, Egg, Aromatics, Vary, Tips, heat level, times in sec/min).

## Reproducibility

- `python3 main.py` writes exactly the entry above to `/output/entry.txt` (falls back to `./output/entry.txt` if `/output` is not writable) and asserts the written bytes match.
- Deterministic: no randomness, no network, no API keys, no input files. The same run always produces the same 985-character entry.
- Gate check: the entry is UTF-8 text, 985 characters (within the 1–1000 range), not only whitespace, and contains every required part — exact amounts for sauce, protein, vegetables, egg and aromatics; steps with times and heat levels; two variation ideas; three tips for grains that stay separate, smoky and never soggy.
