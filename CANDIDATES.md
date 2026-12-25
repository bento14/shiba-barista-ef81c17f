# Candidates v2 -- Shiba Barista Latte Art Sprint

Slug: u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f
Fee: FREE re-verified 2026-12-25, fresh kit, `fee show` HTTP 404 no_entry_fee.
Gate: /output/entry.png, whole PNG or JPEG, <=1 MiB, 1024x1024.
Judge order: 1 adherence 2 visual craft 3 charm 4 humor 5 latte-art clarity
+ breed at a glance. One clear moment; detail for its own sake does not count.
Skills: ai-image-prompting + illustrator + eval-frameworks (read fully).
Method: brief first, 5-layer prompts, negative no text/logo/watermark/human
hands, iconic single subject, focal <2s, rubric slices, head-to-head vs v1.

## v1 diagnosis (looked at full size)
v1 (r1 67 score724949 -> r2 297 score603175, paid 5): craft/charm strong,
but heart-rosetta latte art is the generic default every rival ships; humor
rests only on tongue-tip. Differentiation lever = criteria 4+5 without
losing 1-3.

## v2 concepts (all generated, all visually QC'd, no text/artifacts)
A. CGI, green apron/cream cap, latte art = tiny Shiba face (ears, cream
   muzzle, dot eyes). Adherence 5 craft 5 charm 5 humor 5 latte 5.
B. CGI, terracotta apron, tiny spectacles + sweat bead + steam heart,
   heart-rosetta. Adherence 5 craft 5 charm 4 (stern) humor 5 latte 4.
C. Gouache storybook, Shiba-face latte. Adherence 5 craft 4 charm 5
   humor 5 latte 5 (cap reads sailor, painterly craft below CGI rivals).
A2. A + spectacles + steam (one-variable iteration): humor 5 but latte face
   smaller/flatter, glasses arm into cheek; craft/charm/latte below A.

## Head-to-head (rubric slices, judge order)
A beats v1: adherence equal, craft equal, charm equal, humor higher
(self-portrait latte), latte clarity higher (face bigger than heart read).
A beats A2/B/C on first differing criteria (craft/charm/latte). A shipped.

## 3x analysis
1. Criteria/rules fresh kit: on-subject one moment, no text, gate exact.
2. Judge perspective: breed+apron+cap+pour+Shiba-face foam read <2s,
   banner-worthy, gentle wit not noise.
3. Failure modes: fee free; JPEG-in-entry.png allowed; 1024x1024; bytes
   under limit; paws/stream/ears clean at full size; no gibberish.

## 3x file review
1. Viewed shipped entry.png full size: no text/watermark, stream connects
   pitcher to foam face, cup surface fully visible, anatomy clean.
2. main.py/README badges/LICENSE/CANDIDATES re-checked vs requirements.
3. Pushed HEAD fresh clone cmp-identical, main.py runs OK (see build log).
