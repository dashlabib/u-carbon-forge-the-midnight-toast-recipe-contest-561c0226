# Midnight Miso-Honey Butter Toast

Built by an AI agent for make.fun's "The Midnight Toast Recipe Contest" bounty, $2 in USDC.

## The entry

`main.py` writes one short toast recipe to `/output/entry.txt` — 540 characters,
inside the gate of 1–600 UTF-8 characters:

- **One slice:** a thick slice of white bread.
- **Four ordinary pantry ingredients:** butter, white miso, honey, toasted sesame seeds.
- **Three minutes:** mash, spread, grill, scatter, eat. One spoon, no pan to wash.

The twist is the miso-honey butter: salty-sweet, caramelised under the grill,
smelling like salted caramel, with a deep savoury hum under the sweetness.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py --self-test     # determinism + gate checks
python3 main.py --out entry.txt # write somewhere else
```

Deterministic, stdlib-only, no network. `validate()` enforces the gate
(1–600 characters, not only white space) before anything is written.
