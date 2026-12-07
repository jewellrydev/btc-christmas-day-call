#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes one tight Bitcoin outlook (<=800 chars) to /output/entry.txt.
"""

ENTRY = (
    "Bitcoin is $48,000 on 7 Dec, up 9% in a day \u2014 but the bounce is "
    "short-covering, not buying: $149m of shorts liquidated in 24 hours and "
    "open interest fell $3.65bn to $14.49bn, a two-year low. "
    "Spot ETFs are still bleeding: a record $4.18bn left over ten sessions "
    "to 1 Dec, $190m came back on 2 Dec, then $1.25bn left on 3\u20134 "
    "Dec; November was the worst ETF month ever at \u2212$6.2bn. "
    "The Fed hikes 25bp on 9 Dec (95% priced), so the swing factor is its "
    "2027 dot plot, not the hike. Forced selling is exhausted and BTC rose "
    "the week after seven of the last ten outflow streaks \u2014 so the path "
    "of least resistance is a grind toward the $54,339 retracement. "
    "Call: $54,000 on Christmas Day, range "
    "$46,000\u2013$60,000, 55% confidence. Wrong if ETFs lose $1bn more "
    "in a week or BTC closes under $43,000; then $38,000."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, must be 1-800"
    assert text == text.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
