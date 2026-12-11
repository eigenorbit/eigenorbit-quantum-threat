# Sources

## Part 1: RSA-2048

- Craig Gidney, "How to factor 2048 bit RSA integers with less than a million noisy qubits", arXiv:2505.15917, version 1. https://arxiv.org/abs/2505.15917
- The code and data published with it: Zenodo record 15347487, DOI 10.5281/zenodo.15347487, file `code.zip`, 6,220,929 bytes, md5 `80544b9dfbfe3612cb3727518160c588`, licence CC BY 4.0. https://doi.org/10.5281/zenodo.15347487

## Part 2: error rates

- Austin G. Fowler and Craig Gidney, "Low overhead quantum computation using lattice surgery", arXiv:1808.06709, Section XV (the approximate formula for the logical error rate per round). https://arxiv.org/abs/1808.06709
- The layout that is re-sized (1,399 logical qubits and a 7 x 18 compute region) is from arXiv:2505.15917 and its code, as in part 1.

## Part 3: lattices

- Anthropic, "Galactic quasi-polynomial quantum algorithms for integral and module lattices" (paper 1 of the lattice papers), file `01-quasi-polynomial-quantum-algorithms.pdf` in https://github.com/anthropics/formal-math/tree/main/lattices. The copy we read has md5 `0ac5b2f9c92cf3c509c120912c7a3255`. Parts used: Table 5.1, formula (4.1), Proposition 6.3, Section 8, Remark 23.9, and for `second_pass.py` Definition 3.4, Proposition 3.8 and Sections 31.1 and 31.5.

Two independent analyses of the same paper, cited by the note. Both appeared before our evaluation, which was made without knowing them.

- Ralf Riedinger, "Thermodynamic limits of a quasi-polynomial quantum algorithm for module lattices", arXiv:2612.02416, 1 December 2026. https://arxiv.org/abs/2612.02416
- Tehrani, Buchanan and Lemoudden, "On the Computational Feasibility of Quasi-Polynomial Quantum Algorithms for Integral and Module Lattices: A Reproducibility and Resource Analysis", IACR Cryptology ePrint Archive, Report 2026/3212, received 4 December 2026. https://eprint.iacr.org/2026/3212
