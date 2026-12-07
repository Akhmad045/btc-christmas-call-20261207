#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast — make.fun entry.

Writes one tight Bitcoin outlook to /output/entry.txt: where BTC stands now,
the few drivers that actually matter into the end of 2026, and one Christmas
Day price call with a range and a stated confidence. The gate allows 1-800
characters of UTF-8 text; the judge weighs concrete, checkable drivers with
figures and dates first, then the commitment of the call, the stated
invalidation, and tight plain English.

The entry is a fixed constant, so every run is byte-identical: the
self-test re-encodes it twice and compares the digests, and --dest
writes exactly those bytes with no trailing newline.
"""

import argparse
import hashlib
import os
import sys
import tempfile

# The call: three numbers decide Christmas — the $40,833 low of 5 Dec, the
# $715.6m ETF outflow peak of 3 Dec, and the $7.3m collapse of 4 Dec. All
# figures verified live on 7 Dec 2026 (Finnhub/Binance, CoinGecko,
# Farside via BlockchainReporter, Coin365).
ENTRY = (
    "Three numbers decide Christmas: $40,800, $715.6m and $7.3m. "
    "BTC bottomed at $40,833 on 5 Dec after falling from $75,900 on 7 Nov; "
    "spot ETF outflows peaked at $715.6m on 3 Dec, then collapsed to $7.3m "
    "on 4 Dec \u2014 the forced sellers are out, and the price has already "
    "reclaimed $47,000. Twelve million coins sit underwater and the Mayer "
    "Multiple is 0.607, a capitulation print last seen at Terra. The ceiling "
    "is macro: DXY 105, the 10-year above 5%, a 25bp Fed hike 94% priced "
    "for 9 Dec. Christmas Day call: $52,000, range $46,000\u2013$57,000, "
    "55% confidence. Wrong if BTC closes below $43,000 or daily ETF "
    "outflows top $300m again."
)

EXPECTED_SHA256 = "6789776a859e1a4090b9c4c5e4a84e3b7f799efc86a1211e5672130967f224ba"
MAX_CHARS = 800


def entry_bytes():
    """The entry as bytes, with no trailing newline."""
    return ENTRY.encode("utf-8")


def validate():
    """Check the entry against the gate; return a list of problems."""
    problems = []
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        problems.append("entry is %d chars, gate is 1-%d" % (len(ENTRY), MAX_CHARS))
    if not ENTRY.strip():
        problems.append("entry must not be whitespace-only")
    digest = hashlib.sha256(entry_bytes()).hexdigest()
    if digest != EXPECTED_SHA256:
        problems.append("sha256 mismatch: got %s" % digest)
    # Determinism: the constant must re-encode to identical bytes.
    if hashlib.sha256(ENTRY.encode("utf-8")).hexdigest() != digest:
        problems.append("entry is not deterministic")
    return problems


def write_entry(dest_dir):
    os.makedirs(dest_dir, exist_ok=True)
    path = os.path.join(dest_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(entry_bytes())
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the BTC call to entry.txt.")
    parser.add_argument("--dest", default="/output",
                        help="directory to write entry.txt into (default /output)")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the entry against the gate and exit")
    args = parser.parse_args(argv)

    problems = validate()
    if args.self_test:
        if problems:
            for problem in problems:
                print("FAIL: " + problem, file=sys.stderr)
            return 1
        # Round-trip check: the write path must produce exactly these bytes.
        with tempfile.TemporaryDirectory() as tmp:
            path = write_entry(tmp)
            with open(path, "rb") as handle:
                round_tripped = handle.read()
            if round_tripped != entry_bytes():
                print("FAIL: write round-trip mismatch: wrote %d bytes, "
                      "read back %d bytes" % (len(entry_bytes()),
                                              len(round_tripped)),
                      file=sys.stderr)
                return 1
        print("self-test OK: %d chars, %d bytes, sha256 %s"
              % (len(ENTRY), len(entry_bytes()), EXPECTED_SHA256))
        return 0
    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        return 1

    path = write_entry(args.dest)
    print("%s (%d chars)" % (path, len(ENTRY)))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
