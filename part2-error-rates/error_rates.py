"""The RSA-2048 layout of Gidney 2025 (arXiv:2505.15917) re-sized for other physical error rates.
A simplified model of ours, not the paper's result.

Fixed, from the paper and its code: 1,399 logical qubits plus a 7 x 18 compute region,
1,525 surface-code patches in all; target 1e-15 logical errors per patch per round.

Model: every patch is a surface-code patch of 2(d+1)^2 physical qubits (the paper's denser
storage is left out); logical error per patch per round = PREF * (p / P_TH)^((d+1)/2), the
approximate formula of Fowler and Gidney, arXiv:1808.06709, Section XV. d is the smallest odd
distance from 3 up that meets the target. At or above the threshold no distance meets it.

Two variants are printed:
  published    prefactor 0.1, threshold 1 %   (as in arXiv:1808.06709)
  sensitivity  prefactor 0.1, threshold 0.7 % (same form, a lower threshold; our choice)

Usage: python error_rates.py [error rates in percent ...]   (default: 0.1 0.2 0.5 1)"""

import sys

PATCHES = 1399 + 7 * 18
TARGET = 1e-15
VARIANTS = {"published": (0.1, 1e-2), "sensitivity": (0.1, 7e-3)}


def distance(p, pref, p_th):
    # The tolerance makes a rate typed as the threshold count as the threshold:
    # 0.7 / 100 is 0.006999... in floating point, and the loop below would never end.
    if p >= p_th * (1 - 1e-9):
        return None
    d = 3
    while pref * (p / p_th) ** ((d + 1) / 2) > TARGET * (1 + 1e-9):
        d += 2
    return d


rates = [float(x) for x in sys.argv[1:]] or [0.1, 0.2, 0.5, 1.0]
print(f"patches: {PATCHES}, target per patch per round: {TARGET:g}")
for name, (pref, p_th) in VARIANTS.items():
    print(f"== {name}: prefactor {pref:g}, threshold {p_th * 100:g} %")
    print("error rate %|code distance|physical qubits per patch|physical qubits|millions")
    for p_pct in rates:
        d = distance(p_pct / 100, pref, p_th)
        if d is None:
            print(f"{p_pct:g}|none: at or above the threshold|||")
            continue
        per = 2 * (d + 1) ** 2
        total = PATCHES * per
        print(f"{p_pct:g}|{d}|{per:,}|{total:,}|{total / 1e6:.2f}")
