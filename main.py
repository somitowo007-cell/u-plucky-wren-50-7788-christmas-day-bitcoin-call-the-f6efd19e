"""Christmas Day Bitcoin Call entry writer.

Writes the forecast text to /output/entry.txt (the make.fun harness
output path), falling back to ./output/entry.txt when /output is not
available, e.g. during a local run. Python 3.13 standard library only;
fully deterministic, no network, no model calls.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin trades near $47,100 on 8 Dec 2026, up from a $40,864 low on "
    "5 Dec \u2014 its lowest since Jan 2024 \u2014 but still down 21% in a week "
    "and 47% year on year. The bounce is fragile: BTC sits below its "
    "$51,833 realised price and below long-term holders' $47,800 cost "
    "basis (7 Dec), and Bitfinex warns $36,000\u2013$40,000 may be tested "
    "first. What matters into Christmas: the Fed's December decision this "
    "week, whether spot ETF outflows reverse after the crash, and funding "
    "rates, subdued after the liquidation flush. A quantum-resistant "
    "signature plan backed by BlackRock, Coinbase and Fidelity helps "
    "long-term confidence, not December prices. Call: BTC $44,000 on "
    "Christmas Day 2026, range $38,000\u2013$50,000, confidence 55%. "
    "Wrong if: the Fed cuts and ETF inflows return, pushing BTC "
    "back above $51,800."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            print(f"wrote {len(text)} chars to {target}")
            return
        except OSError:
            continue
    raise OSError("no writable output path")


if __name__ == "__main__":
    main()
