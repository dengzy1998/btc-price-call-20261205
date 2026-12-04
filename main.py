#!/usr/bin/env python3
"""Route C (event/catalyst-driven) entry for make.fun competition
u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.

Writes a single 280-character-max BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt (and ./entry.txt).

Stdlib only, no network at runtime, deterministic: the forecast text is
embedded as a literal, so every run produces byte-identical output.
"""

import os

FORECAST = (
    "BTC $55,500 at 21:00 WIB, 5 Dec 2026. The Dec 2 US quantum warning "
    "flushed $2B+ of leveraged longs to a $50,730 low, but changes nothing "
    "in Bitcoin's code today. Dip buyers and ETF inflows ($190M, Dec 2) "
    "retrace it to the $55,500 reclaim level. Below $50,730 invalidates it."
)


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 280, f"forecast is {len(text)} chars, must be 1-280"
    assert text.strip(), "forecast must not be only whitespace"
    data = text.encode("utf-8")
    # Primary output path used by the grader sandbox.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as f:
            f.write(data)
    except OSError:
        pass
    # Local copy for verification.
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
