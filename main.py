"""Bitcoin Price Tomorrow: One Number, One Reason.

Entry for make.fun bounty u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.

The program writes a single call to /output/entry.txt: one exact Bitcoin
price in USD for the Binance BTC/USDT daily close at 00:00 UTC on 7 Dec
2026 (the day after the entry deadline), plus one sentence of reasoning.

Call (researched 6 Dec 2026, ~08:15 WIB): BTC crashed from ~$59,000 to a
$42,000 low on 4-5 Dec in a $3.9B liquidation cascade driven by the NSA
post-quantum warning, weak US payrolls and two days of spot-ETF outflows
($715.6M + $535.7M), then steadied near $43,150 with Fear & Greed at 8.
The flush cleared leveraged longs, so the close grinds back up toward the
shelf where Friday's bounce stalled, without reclaiming the $45,000 area.
"""

import re

ENTRY = (
    "$44,180 \u2014 The $42,000 liquidation flush cleared leveraged longs, "
    "so with forced sellers exhausted and dip buyers defending that low, "
    "short-covering lifts the close back toward the shelf where Friday's "
    "bounce stalled near $45,000."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280

# One exact price, e.g. $44,180 — no range, band or second guess.
PRICE_RE = re.compile(r"^\$\d{1,3}(,\d{3})*(\.\d+)?$")


def gate_ok(text):
    """Check every rule of the bounty gate; return (ok, problems).

    Mirrors the sealed scorer: /output/entry.txt must be UTF-8 text of
    1-280 characters and not only whitespace, and the entry itself must
    hold exactly one exact price plus one sentence of reasoning — no
    range, band or second number that could read as another call.
    """
    problems = []
    if not isinstance(text, str):
        return False, ["entry is not text"]
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "length %d outside %d-%d characters" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")
    # Exactly one call price: the head of the text (before the em dash)
    # must be a single exact dollar number. Levels named later in the
    # reasoning ($42,000 flush low, $45,000 stall shelf) are past levels,
    # not additional calls, and the rules ask the reasoning to name them.
    head = text.split("\u2014", 1)[0].strip()
    if not PRICE_RE.match(head):
        problems.append("head is not one exact price: %r" % head)
    # The reasoning must be one sentence: a single sentence terminator
    # before the final full stop is not allowed.
    body = text.split("\u2014", 1)[1].strip() if "\u2014" in text else text
    if body.count(".") != 1 or not body.endswith("."):
        problems.append("reasoning is not exactly one sentence")
    return (not problems), problems


def main():
    ok, problems = gate_ok(ENTRY)
    if not ok:
        raise SystemExit("gate failed: " + "; ".join(problems))
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline


if __name__ == "__main__":
    main()
