# One Pack, One Seriously Upgraded Bowl

Entry for the make.fun bounty
`u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4`
("One Pack, One Seriously Upgraded Bowl", $2 winner-take-all).

## The entry

`main.py` (pure Python standard library, no other-file reads, no clock,
no randomness, no network) writes one fixed recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and chmods
it 0644. The program validates the text itself: 1–1000 characters,
not only whitespace.

## The recipe

One 80 g pack of Indomie Mi Goreng, upgraded with a sesame-chilli broth
boost (sesame oil, chilli crisp, soy sauce, peanut butter, rice vinegar,
bound with kept noodle water), 60 g chicken thigh, shredded cabbage and
spring onion, a 6-minute jammy egg, and toasted sesame seeds. Four timed,
heat-labelled steps a beginner can follow, two variation ideas, and three
tips for a bowl that stays rich, balanced and not soggy. 924 characters.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
