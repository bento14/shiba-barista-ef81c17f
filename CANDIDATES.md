# Candidates — Shiba Barista Latte Art Sprint

Slug: u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f
Fee: FREE (kit fee=null; `fee show` -> no_entry_fee, free to enter)
Gate: /output/entry.png, whole PNG or JPEG, <=1 MiB, 1024x1024.
Judge order: 1 adherence (focused Shiba barista pouring latte art into ceramic
cup) 2 visual craft 3 charm 4 humor 5 latte-art clarity + breed at a glance.
One clear moment, detail for its own sake does not count.
Skills: ai-image-prompting + illustrator + eval-frameworks + maximal gate.
Method: 5-layer prompts (subject/context/style/composition/technical),
negative constraints (no text/logo/watermark/signage/human hands), concept
before rendering, focal point <2s, rubric head-to-head sliced by criterion.

## Concepts compared (all generated, all visually QC'd, none had text)
A. Stylized 3D CGI / AAA key-art: green apron, cream cap, tongue out, heart
   rosetta in white cup, warm blurred café. Craft 5, charm 5, humor 4,
   latte 4, adherence 5.
B. Storybook gouache/watercolor: terracotta apron, headscarf, teal cup,
   rosetta leaf, plants/jars. Craft 4, charm 5, humor 3, latte 4,
   adherence 4 (headscarf reads baker/grandma, eyes to viewer not pour,
   busier background).
C. Flat vector poster: navy apron/cap, bold heart, minimal café. Craft 3,
   charm 4, humor 4, latte 5, adherence 5 (cleanest thumbnail, least craft
   depth vs CGI/painterly rivals).

## Iteration
A won the head-to-head on craft+focus. Weakness: cup/latte could be bigger.
A2 regenerated one variable (oversized foreground cup, bolder heart+rosetta,
curled tail prominent, eyes locked on pour). A2 beat A on criterion 5 and 1
with equal craft/charm/humor. A2 shipped.

## 3x analysis
1. Criteria/rules: on-subject, one moment, no text; gate exact.
2. Judge perspective: breed+apron+cap+pour+heart read <2s; banner-worthy;
   tongue-tip concentration is the gentle joke.
3. Failure modes: fee free verified; format JPEG-in-entry.png explicitly
   allowed; 1024x1024; bytes under limit; paws clean; no gibberish.

## 3x file review
1. Viewed final entry.png at full size: no text/watermark, stream connects
   pitcher to heart, cup surface fully visible.
2. Re-checked every named requirement against files (main.py, README badges,
   LICENSE, CANDIDATES, entry image).
3. Verified pushed HEAD clone matches reviewed files and main.py runs.
