"""Compare our rerun of the archive's masked success-rate statistics with the file the archive
ships (assets/masked_success_stats.csv). Rows are matched on (modulus, mask proportion)."""

import csv
import math
import sys


def load(p):
    d = {}
    with open(p, newline="") as f:
        for r in csv.DictReader(f):
            if r["modulus"] == "modulus":  # the shipped file repeats its header
                continue
            k = (int(r["modulus"]), float(r["mask_proportion"]))
            n, s = d.get(k, (0.0, 0.0))  # several rows for one key are added up
            d[k] = (n + float(r["shots"]), s + float(r["successes"]))
    return d


ours, theirs = load(sys.argv[1]), load(sys.argv[2])
keys = sorted(set(ours) & set(theirs))
zs = []
for k in keys:
    (n1, s1), (n2, s2) = ours[k], theirs[k]
    p1, p2 = s1 / n1, s2 / n2
    se = math.sqrt(max(p1 * (1 - p1), 1e-12) / n1 + max(p2 * (1 - p2), 1e-12) / n2)
    zs.append((abs(p1 - p2) / se if se > 1e-9 else 0.0, k, p1, p2))
print(
    "rows in our rerun:",
    len(ours),
    "| matched with the archive's file:",
    len(keys),
    "| moduli covered:",
    len({k[0] for k in keys}),
    "| largest modulus:",
    max(k[0] for k in keys),
)
print(
    "mean absolute difference of success rates:",
    round(sum(abs(z[2] - z[3]) for z in zs) / len(zs), 5),
)
print("largest absolute difference:", round(max(abs(z[2] - z[3]) for z in zs), 5))
for lim in (2, 3, 4):
    print(
        f"rows more than {lim} standard errors apart:",
        sum(z[0] > lim for z in zs),
        "of",
        len(zs),
    )
for z in sorted(zs, reverse=True)[:3]:
    print(
        "  largest:",
        z[1],
        "ours",
        round(z[2], 4),
        "archive",
        round(z[3], 4),
        "z",
        round(z[0], 2),
    )
