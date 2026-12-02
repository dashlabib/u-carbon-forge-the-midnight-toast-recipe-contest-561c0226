"""Midnight Miso-Honey Butter Toast — make.fun entry.

Writes one short toast recipe to /output/entry.txt for
u-carbon-forge-the-midnight-toast-recipe-contest-561c0226
("The Midnight Toast Recipe Contest").

The gate: /output/entry.txt must be UTF-8 text of 1 to 600
characters, not only white space. The recipe below is 540
characters: one slice of bread, four ordinary pantry
ingredients (butter, white miso, honey, toasted sesame seeds),
quantities and steps a first-time cook can follow in 3 minutes.

Deterministic, stdlib-only, no network. Run:
    python3 main.py [--out PATH] [--self-test]
"""

import argparse
import os
import sys

RECIPE = """Midnight Miso-Honey Butter Toast

One thick slice of white bread. Mash 1 tbsp softened butter with 1 tsp white miso and 1 tsp honey until smooth, then spread it edge to edge. Grill for 2-3 minutes, or toast it spread-side up, until the edges turn golden and the topping bubbles and smells like salted caramel. Honey browns fast, so watch it. Scatter 1/2 tsp toasted sesame seeds over the top. Eat it standing in the kitchen, still warm: salty, sweet and buttery, with a deep savoury hum underneath. Three minutes, one spoon, no pan to wash."""

# Gate limits from the competition rules.
MIN_CHARS = 1
MAX_CHARS = 600

DEFAULT_OUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the gate: 1-600 UTF-8 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises UnicodeEncodeError on bad text
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate needs {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")


def write_entry(path: str) -> str:
    validate(RECIPE)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    return RECIPE


def self_test() -> int:
    """Determinism + gate checks, including negative cases."""
    import tempfile

    validate(RECIPE)
    with tempfile.TemporaryDirectory() as tmp:
        first = os.path.join(tmp, "a", "entry.txt")
        second = os.path.join(tmp, "b", "entry.txt")
        write_entry(first)
        write_entry(second)
        with open(first, "rb") as f:
            a = f.read()
        with open(second, "rb") as f:
            b = f.read()
        assert a == b, "runs differ: not deterministic"
        assert a.decode("utf-8") == RECIPE, "written bytes differ from RECIPE"
        assert 1 <= len(RECIPE) <= 600, "gate length violated"
        assert RECIPE.strip(), "entry is blank"
    # Negative cases: the guard must refuse out-of-gate text.
    for bad in ("", "   \n\t  ", "x" * 601):
        try:
            validate(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"validate() accepted out-of-gate text: {bad[:20]!r}")
    print(f"self-test ok: {len(RECIPE)} chars, deterministic, gate enforced")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the toast recipe entry.")
    parser.add_argument(
        "--out",
        default=os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUT),
        help="where to write entry.txt (default: /output/entry.txt)",
    )
    parser.add_argument("--self-test", action="store_true", help="run checks and exit")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    write_entry(args.out)
    print(f"wrote {args.out} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
