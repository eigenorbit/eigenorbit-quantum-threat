"""Piece 3: the number of copies of the class state in paper 1 of Anthropic's lattice papers
("Galactic quasi-polynomial quantum algorithms for integral and module lattices"), evaluated
from the paper's own explicit parameters: Table 5.1 with r = m + 1 and R = 145 m^2
(Proposition 6.3), N = 2 mu w^(kappa-2) (4.1). One execution prepares N/2 copies (Section 8),
so log2 of the copies per execution is log2 N - 1. Only arithmetic; no algorithm is implemented."""
import math

def clog2(x):                      # ceil(log2 x) for a positive integer
    return (x - 1).bit_length()

def params(m):
    r, R = m + 1, 145 * m * m
    lam = clog2(4 * r * R)
    d = 16 * lam * lam
    kappa = clog2(2 * d * R)       # least kappa with 2^kappa >= 2 d R
    w = r * r + 1
    mu = r * r + clog2(16 * kappa * (r + 1))
    log2N = math.log2(2 * mu) + (kappa - 2) * math.log2(w)
    return dict(m=m, r=r, lam=lam, d=d, kappa=kappa, log2N=log2N)

def log2_iteration(m):
    """Section 8's count for one iteration of Proposition 7.5: q = ceil(48 m^1.5) lattices,
    5 executions each (epsilon = 2^-10), circuit and inverse once per sample, and
    m * 3 * ceil(log2(m / eps)) samples with eps = 1/8 (proof of Proposition 7.4);
    each execution prepares about N/2 copies."""
    q = math.isqrt(48 * 48 * m ** 3) + 1
    samples = m * 3 * clog2(8 * m)
    execs = q * 5 * 2 * samples
    return math.log2(execs), math.log2(execs) + params(m)["log2N"] - 1

print("== integral lattices of rank m: the paper's N, copies per execution (N/2), and per iteration")
print("m|lambda|d|kappa|log2 N|log2 copies per execution|log2 executions per iteration|log2 copies per iteration|0.146 m|0.1235 m")
for m in [2, 16, 64, 256, 512, 1024, 2048, 4096, 8192, 9000, 16384]:
    p = params(m); e, c = log2_iteration(m)
    print(f'{m}|{p["lam"]}|{p["d"]}|{p["kappa"]}|{p["log2N"]:.1f}|{p["log2N"] - 1:.1f}|{e:.1f}|{c:.1f}|{0.146*m:.0f}|{0.1235*m:.0f}')

def crossover(c):
    m = 1024
    while params(m)["log2N"] - 1 >= c * m: m += 1
    return m
print("== smallest m at which N/2 (copies per execution) falls below the known running time")
print("classical heuristic 2^(0.146 m):", crossover(0.146))
print("quantum with QRAM 2^(0.1235 m):", crossover(0.1235))

print("== module lattices: lower bound n^(52 k^2) on the rank of some sampling instances (Remark 23.9)")
print("case|n|k|log2 rank >|log2 entries of one Gram matrix >|log2 N at that rank")
for name, n, k in [("ML-KEM-512 (k = 5, as in the paper)", 256, 5),
                   ("ML-KEM-768 (k = 7, our extension)", 256, 7),
                   ("ML-KEM-1024 (k = 9, our extension)", 256, 9),
                   ("rank 2, n = 256", 256, 2), ("rank 1, n = 256", 256, 1)]:
    lr = 52 * k * k * int(math.log2(n))
    p = params(2 ** lr)
    print(f'{name}|{n}|{k}|{lr}|{2*lr}|{p["log2N"]:.3e}')
