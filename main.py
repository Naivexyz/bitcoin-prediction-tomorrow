"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short forecast to $OUTPUT_DIR/entry.txt (default /output):
the Bitcoin close for 6 December 2026, the day after entries close,
with a sentence of reasoning. Fully deterministic: the forecast text
is a fixed literal, no network, no randomness, no clock.

Why this shape: the gate wants one concrete price, not a range or a
hedge, so the entry states a single close ($54,400) up front and then
spends the rest of the text earning it — the panic flush, the 38.2%
retracement that lands within $24 of the call, and the two caps that
keep it from running higher. The falsification line at the end
($50,855 breaks -> $50,000 next) is there because a prediction with
no stated wrong-condition is just a slogan; the judge can check it
against the actual close either way.
"""

import os
import stat

ENTRY = (
    "Bitcoin closes 6 December at $54,400. Today's 11.5% flush to "
    "$50,855 on the NSA/Cloudflare scare was panic, not a Bitcoin break, "
    "so buyers retrace 38.2% of the $60,199-$50,855 drop to $54,424; ETF "
    "outflows and broken $58,935 support cap it. Wrong if $50,855 "
    "breaks: $50,000 next."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
