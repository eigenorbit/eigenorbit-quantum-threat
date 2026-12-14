# Three published estimates, checked

[![Note](https://img.shields.io/badge/note-EigenOrbit%20Benchmarks-1f6feb.svg)](https://benchmarks.eigenorbit.com/quantum-threat/notes/three-published-estimates-checked/?utm_source=github&utm_medium=social&utm_campaign=2026-12-quantum-threat&utm_content=readme)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)

The scripts and run records behind the note ["Three published estimates, checked"](https://benchmarks.eigenorbit.com/quantum-threat/notes/three-published-estimates-checked/?utm_source=github&utm_medium=social&utm_campaign=2026-12-quantum-threat&utm_content=readme) (December 2026). The note reports three checks of published results. Each part of this repository holds the scripts for one of them, the output they printed, and the commands to repeat them.

None of this is a new attack or a new estimate. Parts 1 and 3 are reruns and arithmetic on published material. Part 2 is a rough model of ours, stated below with its limits.

Sources with identifiers are in [`SOURCES.md`](SOURCES.md). All commands below are run from the top folder of this repository.

## Contents

| path | what |
|---|---|
| [`part1-rsa2048/`](part1-rsa2048/) | Part 1: the RSA-2048 estimate of Gidney 2025, rerun from the code published with it |
| [`part2-error-rates/`](part2-error-rates/) | Part 2: the same layout re-sized for other physical error rates |
| [`part3-lattice/`](part3-lattice/) | Part 3: the copy counts of a quasi-polynomial lattice algorithm, from the paper's own parameters |
| [`SOURCES.md`](SOURCES.md) | the papers and the code archive, with identifiers and checksums |
| [`requirements.txt`](requirements.txt) | the two packages part 1 needs |

## Requirements

- Python 3.12 (the runs used 3.12.3).
- Part 1 needs the code archive of Gidney 2025 (see below). Its modules, as used here, import `numpy` and `sympy` (`sympy` brings `mpmath`); `requirements.txt` pins the versions the runs used, numpy 2.5.5 and sympy 1.14.0: `pip install -r requirements.txt`. The archive's own `requirements.txt` lists more packages; they are used by parts of the archive that are not run here.
- Our own scripts (`compare_success.py` and everything in parts 2 and 3) use the Python standard library only. `check_logical.py` imports the archive's code.
- `unzip` and `md5sum` for fetching the archive.

The runs were made on a Linux machine with 8 cores, each job limited to 8 GB of memory.

The scripts are checked with [ruff](https://docs.astral.sh/ruff/) (settings in `ruff.toml`): `ruff check . && ruff format --check .`

## Part 1: the RSA-2048 estimate of Gidney 2025 (`part1-rsa2048/`)

The paper, arXiv:2505.15917, ships its cost model as code (Zenodo 15347487). We ran that code unchanged.

### Get the archive

The archive is not included here. Download it from its source so that what runs is the original:

```
mkdir gidney2025
curl -L -o gidney2025/code.zip "https://zenodo.org/records/15347487/files/code.zip?download=1"
md5sum gidney2025/code.zip        # must print 80544b9dfbfe3612cb3727518160c588
(cd gidney2025 && unzip -q code.zip)
```

The zip has no top folder, so this leaves the archive's `src/` at `gidney2025/src`. That folder is the one that goes on `PYTHONPATH`.

### What each file is

| File | What it is |
|---|---|
| `check_logical.py` | Evaluates the archive's own cost model (`CostConfig.from_params`) at the parameters of all seven rows of Table 5 of the paper (1024 to 8192 bits) and prints the model's values next to the table's printed values. The table values were copied by hand from the paper. Takes one argument: the archive's `src` folder. |
| `check_logical.out` | Its output. |
| `scan_table_n2048.out` | Output of the archive's selection script on the full parameter scan for 2048 bits (commands below). |
| `compare_success.py` | Compares a rerun of the archive's success-rate statistics with the file the archive ships (`assets/masked_success_stats.csv`), row by row, matched on modulus and masking level. Prints the number of matched rows, the mean and largest difference of success rates, and how many rows differ by more than 2, 3 and 4 standard errors. |
| `compare_success.out` | Its output for our rerun. |
| `success_rerun_20k.csv` | Our rerun of the success-rate statistics (4,890 rows, 152,651 bytes). |

### Commands

Logical cost at the seven rows of Table 5 (seconds):

```
python part1-rsa2048/check_logical.py gidney2025/src > check_logical.txt
diff check_logical.txt part1-rsa2048/check_logical.out
```

Full parameter scan for 2048 bits and the selection of the reported configuration. The scan takes under 25 minutes on 8 cores:

```
PYTHONPATH=gidney2025/src python gidney2025/src/facto/algorithm/estimates/main1_generate_cost_table_data.py \
    --csv_path part1-rsa2048/cost_variations_n2048.csv --min_n 2048 --max_n 2048 --power_of_2_multipliers 1
PYTHONPATH=gidney2025/src python gidney2025/src/facto/algorithm/estimates/main5_generate_cost_table.py \
    --csv_path part1-rsa2048/cost_variations_n2048.csv --toffoli_power 1 --qubit_power 3
grep -c '^2048,' part1-rsa2048/cost_variations_n2048.csv
```

The second command prints the table in `scan_table_n2048.out`. The third prints the number of configurations scanned, 534240.

The scan's CSV is not included because of its size. Our copy: 19,237,906 bytes, 534,817 lines (one header line, 576 empty lines, 534,240 data rows), md5 `7f236278beccf2c470c24649436b6c89`. The scan collects its results in order, so a rerun should give the same file; we have not rerun it to confirm the md5.

Success-rate statistics. The archive's own run uses 200,000 shots per row for semiprimes up to 10,000. Ours used 20,000 shots and was stopped after three hours, at 4,890 of the 17,895 rows (978 semiprimes, up to 4,985). The script appends to its output file and resumes from it, so write to a new file, not to the one kept here:

```
PYTHONPATH=gidney2025/src timeout 3h python gidney2025/src/facto/algorithm/sim/main1_sample_masked_success_rates.py \
    --mask_proportions 0 0.01 0.1 0.5 0.9 --max_shots 20_000 --max_semiprime 10000 \
    --save_resume_path my_success_rerun.csv
python part1-rsa2048/compare_success.py my_success_rerun.csv gidney2025/assets/masked_success_stats.csv
```

How many rows finish in three hours depends on the machine. To repeat `compare_success.out` exactly, compare the kept file:

```
python part1-rsa2048/compare_success.py part1-rsa2048/success_rerun_20k.csv gidney2025/assets/masked_success_stats.csv
```

### Limits

- This checks that the archive's code reproduces the paper's tables. It does not check the inputs the paper takes from other work (the qubit cost of cold storage, distance 25, the cost of magic states, the factory layout), the operation times, or whether such a machine can be built.
- The success-rate statistics cover semiprimes up to 10,000 in the archive, and up to 4,985 in our rerun. Nothing here measures the success rate at 2048 bits.
- The agreement of the success rates is closer than two independent samples would give by chance (2 rows beyond two standard errors where about 220 would be expected). Both runs use the archive's sampling and differ only in the number of shots; we have not traced the reason in the code.

## Part 2: the assumed error rate (`part2-error-rates/`)

The paper assumes a physical error rate of 0.1 % for every operation. `error_rates.py` re-sizes the same layout for other error rates with a published rule of thumb for the surface code.

### The model

- 1,399 logical qubits and a 7 x 18 compute region from the paper's 2048-bit configuration: 1,525 patches.
- Every patch is a surface-code patch of 2(d+1)^2 physical qubits. The paper's denser storage is left out, because its figures exist only for 0.1 %.
- Logical error per patch per round = 0.1 x (p / threshold)^((d+1)/2), from Fowler and Gidney, arXiv:1808.06709, Section XV. The code distance d is the smallest odd number from 3 up that brings this to 10^-15 or below.
- Two variants: threshold 1 % as published, and threshold 0.7 % as a sensitivity check of ours.
- At or above the threshold no distance meets the target, so the model gives no size.

### Commands

```
python part2-error-rates/error_rates.py > error_rates.txt          # default rates 0.1 0.2 0.5 1 (percent)
diff error_rates.txt part2-error-rates/error_rates.out
python part2-error-rates/error_rates.py 0.3 0.7                     # any other rates, in percent
```

### Limits

- This is a rough model of ours, not the paper's method. At 0.1 % it gives distance 27 and 2.39 million physical qubits; the paper uses distance 25 from newer fits that exist only at 0.1 %, and reports fewer than one million qubits with its denser storage.
- The formula is approximate, tied to a simple decoder, and has two constants. The figures at 0.5 % depend strongly on the threshold: 27 million at 1 %, 112 million at 0.7 %.
- One error rate is not a full noise model. Measurement, idling and leakage errors are left out, and the cost of magic states is not re-sized.
- It is not a prediction for any machine.

## Part 3: the lattice algorithm, by its own numbers (`part3-lattice/`)

Arithmetic on the parameters printed in Anthropic's paper "Galactic quasi-polynomial quantum algorithms for integral and module lattices". No algorithm is implemented.

### What each file is

| File | What it computes |
|---|---|
| `copies.py` | For integral lattices of rank m: the paper's parameters from Table 5.1 (with r = m + 1 and R = 145 m^2, Proposition 6.3) and N = 2 mu w^(kappa-2), formula (4.1). One execution prepares N/2 copies of the class state (Section 8), so the column "log2 copies per execution" is log2 N - 1. Also the executions and copies per iteration as counted in Section 8, the smallest rank at which N/2 falls below 2^(0.146 m) and 2^(0.1235 m), and for module lattices the rank bound n^(52 k^2) of Remark 23.9. |
| `second_pass.py` | (1) The paper's approximation in words for its later decoder, about (k r)^(log R) copies with R = (12 m)^2, taking k = r. (2) A lower bound on the qubits in one class state, 4 r^2 d, from our reading of Definition 3.4 (one qubit per matrix entry). (3) For the family of parameters that extends ML-KEM-512 (k = 5) to larger ring degree n: the copy counts at the rank bound, next to an assumed attack cost 2^(c n) for c = 0.2, 0.42 and 1.0. |
| `copies.out`, `second_pass.out` | Their outputs. |

### Commands

```
python part3-lattice/copies.py > copies.txt && diff copies.txt part3-lattice/copies.out
python part3-lattice/second_pass.py > second_pass.txt && diff second_pass.txt part3-lattice/second_pass.out
```

`second_pass.py` loads `copies.py` from its own folder.

### Limits

- These are the costs of the algorithm as its proof states them. Proofs usually ask for more than a computation needs. They are not a lower bound on attacks.
- Section (1) of `second_pass.py` uses an approximation the paper gives in words; it is 8 in the exponent away from the one value the paper prints for it (543 against about 551 at rank 1,024).
- Section (2) rests on our reading of one definition.
- Section (3) rests on a lower bound for the rank, on constants from proofs, and on an assumed attack cost; the paper itself states its result for module lattices only "for all sufficiently large n".
- The copy counts in Section (3) are printed as log2 N; the copies per execution are one less in log2, which does not change any printed digit there.

## Where each figure of the note comes from

| Figure in the note | Script | Output and line |
|---|---|---|
| 534,240 parameter choices for 2048 bits | archive's `main1_generate_cost_table_data.py` | Not printed by any script: it is the number of data rows of the scan's CSV, `grep -c '^2048,'` (see part 1 commands). The CSV is not included. |
| 1,399 logical qubits, 6.5 billion Toffolis | archive's `main5_generate_cost_table.py`; `check_logical.py` | `scan_table_n2048.out`, the 2048 row (`6.5e+09`, `1_399`); `check_logical.out`, row `2048` (`6.497e+09`, `1399`) |
| The six other rows of the table agree to every printed digit | `check_logical.py` | `check_logical.out`, rows 1024, 1536, 3072, 4096, 6144, 8192: columns `_code` against `_paper` |
| Success statistics: the rows covered agree with the published file | `compare_success.py` | `compare_success.out`: 4890 rows, all 4890 matched; mean difference 0.00095, largest 0.00835; 2 rows beyond 2 standard errors, none beyond 3 |
| A few million physical qubits at 0.1 % | `error_rates.py` | `error_rates.out`, row `0.1`: 2.39 million (published formula), 3.53 million (threshold 0.7 %) |
| Tens of millions at 0.5 % | `error_rates.py` | `error_rates.out`, row `0.5`: 26.95 million (published formula). With threshold 0.7 % it is 112.44 million, above a hundred million. |
| None at 1 % and above | `error_rates.py` | `error_rates.out`, row `1`: "none: at or above the threshold" in both variants |
| 2^840 copies per execution at rank 1,024 | `copies.py` | `copies.out`, row `1024`, column "log2 copies per execution": 840.1 |
| 8,795, the rank below which known classical methods are faster | `copies.py` | `copies.out`, line "classical heuristic 2^(0.146 m): 8795" |
| About 2^71 copies per execution at rank 2 | `copies.py` | `copies.out`, row `2`, column "log2 copies per execution": 70.8 |
| ML-KEM-512: rank above 2^10,400 | `copies.py` | `copies.out`, module lattices, row "ML-KEM-512", column "log2 rank >": 10400 (the paper's bound n^(52 k^2) with n = 256, k = 5) |
| Ring degree "billions to tens of billions, depending on the attack cost assumed" for the ML-KEM-512 family | `second_pass.py` | `second_pass.out`, section (3). The copy count falls below 2^(0.2 n) between log2 n = 35 and 36 (n from 34 to 69 billion), below 2^(0.42 n) between 34 and 35 (17 to 34 billion), and below 2^(1.0 n) between 32 and 33 (4.3 to 8.6 billion). |

The figures the note attributes to the papers themselves (about 2^840 and about 8,800 in the paper, 2^840 and about 6,000 in Riedinger's) are read from those papers, not computed here.

## What is not included, and why

- **The code archive of Gidney 2025.** Download it from Zenodo (above), so that what runs is the published original.
- **The scan's CSV** (`cost_variations_n2048.csv`, 19 MB). The commands above regenerate it; size, row count and md5 are given.
- **Success-rate statistics for semiprimes from 4,985 to 10,000.** Our rerun stopped at its time limit; that range was not rerun.
- **Any per-machine figures for part 2.** The note names no machine, and a single reported error rate says little about a machine a thousand times larger. `error_rates.py` takes error rates only.
- **The papers.** They are third-party documents; `SOURCES.md` says where to find them.

## Citation

```bibtex
@misc{eigenorbit2026estimates,
  title        = {Three published estimates, checked},
  author       = {{EigenOrbit}},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://benchmarks.eigenorbit.com/quantum-threat/notes/three-published-estimates-checked/}},
  note         = {Scripts and run records: \url{https://github.com/eigenorbit/eigenorbit-quantum-threat}}
}
```

## License

Apache-2.0, see [LICENSE](LICENSE). It covers the scripts and outputs in this repository. The code archive and the papers they refer to are third-party works under their own terms (see `SOURCES.md`).
