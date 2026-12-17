# RESEARCH.md

## 1. Requirements and Gate

This is a new Make Fun entry for the Pantry Rescue Recipe brief, using the slug `u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9`. The required deliverable is one plain-text recipe card named `entry.txt`, written by the program to `MAKEFUN_OUTPUT_DIR` when that variable is set and otherwise to `/output`. The program must create the output directory if needed, write UTF-8, and assert its own result before finishing.

The character gate is 600–950 characters inclusive, with a strict absolute cap of 1000 characters. The brief's operational target is 840–950 characters. To reconcile that target with the required 0.75–0.98× safety band against the 950-character gate, the editing target is 840–931 characters: 0.884–0.980× the gate. A result at 932–950 could pass the brief's requested band, but it would exceed the stated 0.98× safety preference, so the preferred landing zone is 840–931. The program will enforce the binding 600–950 gate and the 1000-character cap, while the final text is planned around 900 characters.

The card must contain several lines and, in substance: ingredients, exact ratios, a step-by-step method, and one pro tip. It must be a genuinely useful late-night dish made from cupboard stock without a shop trip. Recipe detail must include exact grams or millilitres, pan size, heat level, cooking minutes, and a ratio that scales. It should also include one scene-native example, a pro tip that fixes texture, and an identifiable expensive dish or meal that the pantry version replaces. Nothing about another entrant's entry may be claimed from outside the supplied brief.

The final editorial checklist is: length inside the band; at least one working concrete number rather than a vague time marker; a final clause with concrete escalation rather than a summary; no more than two headline or scaling anchor numbers; no ledger arithmetic; visible actions in the method; and a direct finish. Here the working anchor is the dry-mix-to-liquid ratio, with the one-serving ingredient base as the second anchor. The remaining numerical details are operational measurements explicitly required for clarity. The final clause gives a direct adjustment for either texture problem. No totals are calculated or compared as bookkeeping.

## 2. Rank and Field: Blind Titles Only, Honest Saturation Check

The field contains 8,272 rival submissions. The available view is blind: only titles are visible to competitors, while entry contents are withheld. I have not read, searched for, or inspected any rival contents, and I have not read any winners. Any pattern described here is therefore an inference from the judge brief and the coordinator's sampled title counts, not a claim about what existing recipes contain or what won.

Coordinator-sampled title counts are: midnight 1,189; noodles 658; peanut 559; chili/chilli about 523; crispy 225; garlic 145; egg 132; rice 127; tuna 122; crisp 101; chickpea 236; bean 62; and miso 66. These are samples of title wording, not a claim that every count represents the same dish, and overlap between counts cannot be calculated from the supplied data. In particular, midnight is highly saturated, so it should not be the title's only hook.

The saturation check identifies four clusters that the entry must avoid entirely: peanut-noodle, chili-crisp, chickpea, and tuna. Their sampled words and nearby title themes make them poor differentiation territory. The chosen concept uses red lentils, oats, vinegar, and cumin as its flavour architecture; it does not use an ingredient or title hook from any prohibited cluster. The title deliberately avoids the high-count words midnight, noodles, peanut, chili/chilli, and crispy/crisp. Garlic is present in the recipe because it adds aroma and the brief itself supplies a savoury garlic-and-vinegar possibility, but it is not the title hook and is not part of a prohibited cluster.

The winner pattern can only be inferred from the supplied pairwise judge brief: first usefulness, then clarity, then flavour. A likely strong entry is therefore one that a tired cook can execute tonight with cupboard ingredients, whose measurements and timing remove guesswork, and whose final flavour feels deliberate rather than merely edible. The pantry dish should promise a vivid result, give one useful texture correction, and show how it substitutes for an expensive familiar meal. The selected red-lentil and oat porridge meets that pattern through vinegar, cumin, and browned garlic, a visible pan method, and a correction for glueiness. This is a brief-based inference, not knowledge of a winning recipe.

## 3. Rules and Competition Mechanics

The specified rules include `Force_Last`, a quota, blind rounds, a Swiss-and-playoff structure, and a smaller-text tiebreak. `Force_Last` is treated as the supplied last-entry priority rule: it must not be ignored when comparing equal entries. The quota must be respected, so the program and files are kept to the requested single-entry deliverables and no extra test artifacts are added to the repository. Blind rounds mean that judging cannot be improved by copying visible rival copy; the entrant must rely on the supplied brief, while contents remain withheld. The Swiss-and-playoff format means quality should be robust in repeated pairwise comparisons before a place is secured, not merely attractive to the author. If entries remain tied, smaller text wins, making precise, non-padded editing relevant after usefulness, clarity, and flavour are equal.

No git operation or competition submission is requested in this task. Local generation and validation are enough. The deterministic program is particularly important: the same source should always yield exactly the same card, byte encoding, length, and hash. The working copy is kept separate from the target repository, and the target repository is populated directly with the required files.

## 4. Judge Criteria, Quoted in Order

The binding pairwise criteria, quoted in order, are:

1. usefulness
2. clarity
3. flavour

Usefulness means the cook can actually complete a worthwhile dish tonight from cupboard ingredients without needing an additional shop trip. Clarity means the ingredient quantities, scalable ratio, pan size, heat setting, sequence, and minutes are exact and easy to follow. Flavour means the result tastes genuinely good, with enough specifics to create a satisfying dish rather than merely an edible one.

The pairwise order matters: usefulness is checked before clarity, and clarity before flavour. The card should therefore not spend its opening on atmosphere or cleverness. It should state what is needed and that no shop trip is required, then give an unambiguous procedure. The flavour details follow once execution is secure: browned garlic, cumin, vinegar, pepper, and a texture correction turn the staples into a plausible bowl of spiced dal rather than plain cooked grains.

## 5. Candidates, Criteria 1–2 Scoring, and Editorial Risk

### Candidate A: Red lentil and oat savoury porridge with fried garlic and vinegar

Ingredients are 50 g red lentils, 30 g rolled oats, 240 ml water or stock, garlic, oil, vinegar, cumin, salt, and pepper. The working ratio is 3 ml liquid per 1 g of combined dry mix; doubling all quantities keeps the pan size and cooking time unchanged. The method uses an 18 cm saucepan over medium heat, fries chopped garlic for 60 seconds, toasts the dry mix for 30 seconds, then simmers covered for 8 minutes before a one-minute reduction and short rest.

Criterion 1, usefulness: 9/10. It uses durable, familiar staples, serves one tired cook directly, takes about ten minutes, and explicitly avoids a shop trip. The vinegar addition gives the plain staples a clear savoury-acidic lift.

Criterion 2, clarity: 9/10. Ingredient weights, liquid volume, ratio, pan diameter, heat, order, and minutes are all supplied. The ratio and doubling instruction make the method scale without rewriting it.

Editorial risk: REVISE — the first formulation risked vague texture language. The card must specify pale-gold garlic, a bare simmer, and one precise off-heat whisking correction; those revisions are made before choosing it.

### Candidate B: Couscous with sardine, lemon, and peas

Ingredients are 60 g couscous, one sardine tin, peas, lemon, and oil. It uses a 1:1 volume hydration ratio, boiling water, and a covered rest.

Criterion 1, usefulness: 7/10. The method is quick, but lemon and frozen peas may not be in the cupboard, while sardines are less universally available; the late-night premise becomes less dependable.

Criterion 2, clarity: 8/10. The hydration rest is simple, but volume ratios and a whole tin of fish are less convenient to scale accurately than weighed dry ingredients and millilitres.

Editorial risk: VETO — it relies on perishable and non-universal ingredients that weaken the no-shop promise, and its fish-and-lemon centre is less broadly useful than a savoury grain-and-lentil bowl.

### Candidate C: Cornmeal mush with white beans and rosemary

Ingredients are 60 g cornmeal, half a tin of white beans, rosemary, garlic, oil, and water. The draft ratio is 1:5 cornmeal to water, whisked from cold and simmered for 12 minutes.

Criterion 1, usefulness: 8/10. It is pantry-led and hands-off enough, but cornmeal is less common than oats or lentils, and the long simmer is less attractive at night.

Criterion 2, clarity: 8/10. The cold-water start and 12-minute simmer are precise, but beans require draining and portioning, adding avoidable work for one person.

Editorial risk: VETO — bean is adjacent to the explicitly excluded bean-and-chickpea saturation cluster, and the bean preparation weakens the clean, quick one-bowl use case.

### Candidate D: Miso-butter rice with egg

This was considered only to test saturation, then rejected. It scores usefulness 8/10 for being quick and 7/10 for clarity because rice timing depends on the grain, but its title ingredients are saturated.

Editorial risk: VETO — egg, rice, and miso all collide with sampled title clusters, and the central flavour depends on a specific condiment rather than a pantry-staple rescue.

### Choice and reason

Candidate A is selected. It has the strongest combined criterion 1 and criterion 2 profile, carries a credible flavour payoff through cumin, browned garlic, vinegar, and pepper, and includes a texture pro tip that fixes the specific oat-and-lentil failure mode. It is also the strongest differentiator among the viable concepts without using a prohibited cluster. The choice is not based on being the shortest or sweetest; candidate B is much shorter but less dependable from a cupboard, while candidate D is catchy but too close to saturated themes. Candidate A best matches the binding usefulness-first ordering.

The intended visible action is concrete: fry, stir, boil, simmer, uncover, whisk, adjust, and serve. The final clause escalates in a useful way: too-thick porridge gets measured hot water in small additions, while loose porridge gets another minute of simmering. It does not summarize the method or map steps back to a checklist. The one working numeric anchor is the liquid-to-dry-mix ratio; the base amount gives a second scaling anchor. There is no ledger arithmetic or ingredient tally.

3-word angle: red lentil porridge
Criterion 1: usefulness -> no shop trip
Criterion 2: clarity -> cook 8 minutes
