"""Christmas Day Bitcoin Call entry.

Writes one tight English BTC outlook to /output/entry.txt.
The argument pairs the dated receipts of the December slide with
the receipts of the rebound, names the drivers that matter into
Christmas, states what would prove the call wrong, and ends with
one headline price, a range, and a stated confidence.
"""

ENTRY = (
    "Bitcoin is rebounding inside a downtrend, not reversing it. "
    "Receipts: $60,378 on Dec 1, a $42,000 intraday low and $45,500 "
    "close on Dec 4, about $40,800 over the weekend, weakest since "
    "Jan 2024, then $46,429 on Dec 6 and $47,684 on Dec 7, up 2.7% "
    "that day. That is still 20% down in seven days and 47% year to "
    "date. Easing quantum fears and pre-FOMC positioning explain the "
    "bounce; neither repairs the trend. Into Christmas, thin holiday "
    "liquidity can exaggerate moves, but without a dovish FOMC "
    "surprise or a reclaim above $52,000, sellers keep control. A "
    "hawkish FOMC or break below $40,800 proves this too optimistic; "
    "a dovish surprise and close above $52,000 proves it too cautious. "
    "Verdict: Christmas Day BTC $46,500, range $41,000-$52,000, "
    "58% confidence."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
