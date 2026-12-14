"""Evaluate the archive's own cost model at the parameters of Table 5 of arXiv:2505.15917 and
print what it returns next to the table's printed values. No code of the archive is changed.

Usage: python check_logical.py <the archive's src folder>"""

import sys

sys.path.insert(0, sys.argv[1])  # the archive is not a package; its src goes on the path
from facto.algorithm.estimates._cost_config import CostConfig  # noqa: E402

# n: (s, ell, w1, w3, w4, f, m, deviant %, E(shots), Toffolis, qubits) as printed in Table 5
TABLE5 = {
    1024: (8, 18, 6, 3, 6, 28, 640, 2.87, 9.4, 1.1e9, 742),
    1536: (8, 21, 6, 3, 5, 31, 960, 1.83, 9.3, 3.1e9, 1074),
    2048: (8, 21, 6, 3, 5, 33, 1280, 1.25, 9.2, 6.5e9, 1399),
    3072: (8, 21, 6, 3, 5, 35, 1920, 0.91, 9.2, 1.9e10, 2043),
    4096: (8, 24, 6, 3, 5, 36, 2560, 0.80, 9.2, 4.0e10, 2692),
    6144: (8, 24, 6, 3, 5, 39, 3840, 0.42, 9.1, 1.2e11, 3978),
    8192: (8, 24, 6, 3, 5, 40, 5120, 0.40, 9.1, 2.7e11, 5261),
}
print(
    "n,m_code,m_paper,dlog_register,deviant_code_pct,deviant_paper_pct,shots_code,shots_paper,"
    "toffolis_code,toffolis_paper,qubits_code,qubits_paper"
)
for n, (s, ell, w1, w3, w4, f, m, dev, shots, tof, q) in TABLE5.items():
    c = CostConfig.from_params(n=n, l=ell, s=s, w1=w1, w3=w3, w4=w4, len_acc=f)
    e = c.conf
    print(
        n,
        e.num_input_qubits,
        m,
        e.len_dlog_accumulator,
        round(100 * (1 - c.keep_rate), 2),
        dev,
        round((s + 1) / c.keep_rate / 0.99, 2),
        shots,
        f"{c.toffolis:.3e}",
        f"{tof:.1e}",
        e.estimated_logical_qubits,
        q,
        sep=",",
    )
