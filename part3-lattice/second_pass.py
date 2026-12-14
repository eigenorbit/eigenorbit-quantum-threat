"""Part 3, second pass. Arithmetic only.
(1) The later decoder (Part 5): the paper says "the total number of copies is about (k r)^(log R)",
    with r = m + 1 and R = (12 m)^2 for the list decoder; we take k = r (forms of odd determinant)
    and check against the one printed value, about 2^551 at m = 1024.
(2) A lower bound on the size of one class state in Part 1: the basis states hold a matrix T with
    r x nu integer entries, nu = 4 r d (Definition 3.4, Proposition 3.8); at least one qubit each.
(3) For the family that extends ML-KEM-512 to growing n: the rank bound n^(52 k^2) with k = 5,
    the copy count at that rank, and the ring degree at which it would fall below 2^(c n)."""

import contextlib
import importlib.util
import io
import math
import pathlib

# copies.py is a script, not a module: load it from this folder without its printout.
spec = importlib.util.spec_from_file_location(
    "copies", pathlib.Path(__file__).with_name("copies.py")
)
copies = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(copies)


def part5(m):
    return 2 * math.log2(m + 1) * 2 * math.log2(12 * m)


print("== (1) later decoder, approximate: log2 copies ~ 4 log2(m+1) log2(12m)")
print("m|part 1 log2 N|part 5 approx|0.146 m")
for m in [16, 256, 1024, 2048, 4096, 8192]:
    print(f"{m}|{copies.params(m)['log2N']:.0f}|{part5(m):.0f}|{0.146 * m:.0f}")
m = 1024
while part5(m) >= 0.146 * m:
    m += 1
print(
    "part 5 approx falls below 2^(0.146 m) at m =",
    m,
    "(printed value at 1024: 551; approx gives",
    round(part5(1024)),
    ")",
)

print("== (2) qubits in one class state, lower bound 4 r^2 d")
for m in [2, 16, 256, 1024]:
    p = copies.params(m)
    q = 4 * p["r"] ** 2 * p["d"]
    e, c = copies.log2_iteration(m)
    print(
        f"m={m}: at least {q:.3g} qubits = 2^{math.log2(q):.1f}; copies x qubits per iteration >= 2^{c + math.log2(q):.0f}"
    )

print(
    "== (3) family extending ML-KEM-512 (k = 5): log2 of the copy counts at the rank bound, against c*n"
)
print(
    "log2 n|log2 rank >|log2 N (part 1 formula; copies per execution are N/2)|log2 copies (part 5 approx)|0.2 n|0.42 n|1.0 n"
)
for j in [8, 16, 24, 30, 32, 33, 34, 35, 36, 38, 40]:
    lr = 52 * 25 * j
    n = 2**j
    p1 = copies.params(2**lr)["log2N"]
    p5 = 4 * lr * (lr + math.log2(12))
    print(f"{j}|{lr}|{p1:.3e}|{p5:.3e}|{0.2 * n:.3e}|{0.42 * n:.3e}|{1.0 * n:.3e}")
