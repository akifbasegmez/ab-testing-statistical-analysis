"""Reproduce the original report's aggregate conversion analysis."""
import csv
from math import erfc, sqrt
from pathlib import Path
from statistics import NormalDist

with Path(__file__).with_name("experiment-summary.csv").open(newline="") as f:
    rows = {r["variant"]: (int(r["users"]), int(r["conversions"]))
            for r in csv.DictReader(f)}
na, xa = rows["A"]
nb, xb = rows["B"]
a, b = xa / na, xb / nb
pooled = (xa + xb) / (na + nb)
z = (b - a) / sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
p = erfc(z / sqrt(2)) / 2
critical = NormalDist().inv_cdf(0.975)
se = sqrt(a * (1 - a) / na + b * (1 - b) / nb)
lo, hi = (b - a) - critical * se, (b - a) + critical * se
for label, rate, n in (("A", a, na), ("B", b, nb)):
    margin = critical * sqrt(rate * (1 - rate) / n)
    print(f"{label}: {rate:.2%}; 95% CI [{rate-margin:.2%}, {rate+margin:.2%}]")
print(f"Absolute lift: {(b - a) * 100:.2f} pp; relative lift: {b / a - 1:.2%}")
print(f"z = {z:.4f}; one-sided p = {p:.4g}")
print(f"95% CI for difference: [{lo * 100:.2f}, {hi * 100:.2f}] pp")
