"""Reproduce conversion statistics from the de-identified event data.

An alternative event CSV can be supplied as an argument. Its columns must be timestamp, test_group, conversion.
"""
import csv
import sys
from collections import defaultdict
from datetime import date
from math import erfc, sqrt
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

def load_daily(path):
    with path.open(newline="", encoding="utf-8") as f:
        return {(r["date"], r["variant"]): (int(r["users"]), int(r["conversions"]))
                for r in csv.DictReader(f)}

def aggregate_events(path):
    counts = defaultdict(lambda: [0, 0])
    with path.open(newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            day = date.fromisoformat(r["timestamp"][:10]).isoformat()
            variant, converted = r["test_group"].upper(), int(r["conversion"])
            if variant not in ("A", "B") or converted not in (0, 1):
                raise ValueError("Unexpected variant or conversion value.")
            counts[day, variant][0] += 1
            counts[day, variant][1] += converted
    return {key: tuple(value) for key, value in counts.items()}

def analyze(daily):
    groups = {g: tuple(sum(v[i] for k, v in daily.items() if k[1] == g)
                       for i in (0, 1)) for g in ("A", "B")}
    na, xa = groups["A"]
    nb, xb = groups["B"]
    a, b = xa / na, xb / nb
    pooled = (xa + xb) / (na + nb)
    z = (b - a) / sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    p = erfc(z / sqrt(2)) / 2
    critical = NormalDist().inv_cdf(0.975)
    se = sqrt(a * (1 - a) / na + b * (1 - b) / nb)
    lo, hi = (b - a) - critical * se, (b - a) + critical * se
    days = sorted({k[0] for k in daily})
    wins = sum(daily[d, "B"][1] / daily[d, "B"][0] >
               daily[d, "A"][1] / daily[d, "A"][0] for d in days)
    srm_p = erfc(abs(na - nb) / sqrt(2 * (na + nb)))
    print(f"Study: {days[0]} to {days[-1]} ({(date.fromisoformat(days[-1]) - date.fromisoformat(days[0])).days + 1} calendar days)")
    print(f"Total users: {na + nb:,}")
    for label, rate, n, converted in (("A", a, na, xa), ("B", b, nb, xb)):
        margin = critical * sqrt(rate * (1 - rate) / n)
        print(f"{label}: {converted:,}/{n:,} = {rate:.2%}; 95% CI [{rate-margin:.2%}, {rate+margin:.2%}]")
    print(f"Absolute lift: {(b - a) * 100:.2f} pp; relative lift: {b / a - 1:.2%}")
    print(f"z = {z:.4f}; one-sided p = {p:.4g}")
    print(f"95% CI for difference: [{lo * 100:.2f}, {hi * 100:.2f}] pp")
    print(f"50/50 sample-ratio check (chi-square, 1 df): p = {srm_p:.3f}")
    print(f"B exceeds A on {wins}/{len(days)} days")

if __name__ == "__main__":
    published = load_daily(ROOT / "daily-conversion.csv")
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ab-test-event-data.csv"
    observed = aggregate_events(source)
    if observed != published:
        raise ValueError("Event data does not match the published aggregates.")
    print("Event data matches published daily counts.")
    analyze(observed)
