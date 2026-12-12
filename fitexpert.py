"""A transparent reference implementation for a single, illustrative garment."""

import argparse
from dataclasses import dataclass
from math import isfinite

STRETCH = {
    "jersey_knit": 1.5,
    "silk_charmeuse": 0.75,
    "structured_crepe": 0.5,
    "lace_overlay": 0.5,
    "beaded_embellished": 0.25,
}
# Ordered bust, waist and hip ranges in inches. Adjacent bands overlap.
CHART = {
    size: tuple((base + 2 * i, base + 2 * i + 3) for base in (30, 23, 33))
    for i, size in enumerate(("XS", "S", "M", "L", "XL", "XXL"))
}


@dataclass(frozen=True)
class Decision:
    verdict: str
    size: str | None
    reason: str


def recommend(bust, waist, hips, *, fabric, policy_bias=True, runs_small=False):
    """Prefer a full chart match before considering fabric stretch."""
    if fabric not in STRETCH:
        raise ValueError("Unknown fabric")
    measurements = (bust, waist, hips)
    if not all(isfinite(n) and n > 0 for n in measurements):
        raise ValueError("Measurements must be positive and finite")
    adjusted = tuple(n + (0.5 if runs_small else 0) for n in measurements)
    threshold = 0.80 if policy_bias else 0.85
    for tolerance in (0, STRETCH[fabric]):
        for size, ranges in CHART.items():
            pairs = list(zip(adjusted, ranges, strict=True))
            if not all(lo <= n <= hi + tolerance for n, (lo, hi) in pairs):
                continue
            position = max((n - lo) / (hi - lo) for n, (lo, hi) in pairs)
            if position <= threshold:
                return Decision(
                    "SAFE BUY",
                    size,
                    "All three measurements are inside the comfort band.",
                )
            larger = list(CHART)[list(CHART).index(size) + 1 :]
            if larger and all(
                lo <= n <= hi
                for n, (lo, hi) in zip(adjusted, CHART[larger[0]], strict=True)
            ):
                return Decision(
                    "SIZE UP",
                    larger[0],
                    f"Near the {size} limit. The next size fits all three measurements.",
                )
            reason = "Requires fabric stretch" if tolerance else "Near a size boundary"
            return Decision(
                "REVIEW", size, reason + " with no verified larger fit. Ask a stylist."
            )
    return Decision("FIT RISK", None, "No single size covers all measurements.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("bust", "waist", "hips"):
        parser.add_argument(field, type=float, help="inches")
    parser.add_argument("--fabric", choices=STRETCH, default="structured_crepe")
    parser.add_argument("--runs-small", action="store_true")
    parser.add_argument(
        "--standard", action="store_true", help="Use the 85%% threshold"
    )
    args = parser.parse_args()
    try:
        result = recommend(
            args.bust,
            args.waist,
            args.hips,
            fabric=args.fabric,
            runs_small=args.runs_small,
            policy_bias=not args.standard,
        )
    except ValueError as exc:
        parser.error(str(exc))
    print(result.verdict, result.size or "—", result.reason, sep=" | ")
