# Reliability-Gated Distillation from Quantum Teachers

Research code for the paper **"Bounding Negative Transfer: Reliability-Gated
Distillation from Quantum Teachers."**

> **Anonymized for double-anonymous review.** This repository must not be linked
> from the submission. Publish an anonymized mirror (see
> [`ANONYMIZATION.md`](ANONYMIZATION.md)) and cite that URL instead. Do not add
> author names, affiliations, or identifying links until acceptance.

---

## What this is

Quantum machine learning (QML) models are attractive **teachers** for classical
students, but they are unreliable in a *dataset-dependent* way: a teacher family
that excels on one series can diverge on another. Naively distilling from such a
teacher transfers its failures into the student — **negative transfer**.

The contribution here is a **reliability gate**: a validation-based score
`r_global` (teacher MASE vs. a naive persistence baseline) that modulates the
distillation terms. It **bounds negative transfer by construction**, needs no
access to the teacher's internals, and adds no trainable parameters. The student
is a **neuro-symbolic Cellular Neural Network (CeNN)** used as a *controlled
testbed*, not a state-of-the-art forecaster.

## Results at a glance

Four claims were pre-registered and reported honestly — including the two that
failed:

| Claim | Statement | Result |
|------:|-----------|:------:|
| **C1** | Negative-transfer protection on unreliable teachers (`r_global < 0.5`) | **PASS** (12/12 cases) |
| **C2** | Bounded cost (≤ 10%) on reliable teachers (`r_global ≥ 0.9`) | **FAIL** (worst 44.6%, avg 5.3%) |
| **C3** | Mechanism is teacher-agnostic (holds for all 4 families) | **PASS** |
| **C4** | Emulation head reproduces observables (median Pearson ≥ 0.9) | **FAIL** (0.52–0.85) |

Framing: *the gate is the contribution, the student is the testbed, and
transparent reporting of failed hypotheses is a strength.*

## Repository structure

```
.
├── README.md                 # this file
├── LICENSE                   # MIT (copyright anonymized for review)
├── ANONYMIZATION.md          # how to build the double-anonymous mirror
├── CITATION.cff              # citation metadata (author fields omitted for now)
├── pyproject.toml            # installable package (src/mq_cenn)
├── requirements.txt          # pip dependencies (pin before submitting)
├── environment.yml           # conda alternative
├── Makefile                  # setup | data | run | figures | checksums | ...
├── configs/
│   └── default.yaml          # all hyperparameters, grounded in the paper
├── scripts/
│   ├── download_data.py      # dataset fetch/preprocess (template + sources)
│   ├── run_all.py            # benchmark entry point (wire to mq_cenn)
│   ├── make_checksums.py     # SHA-256 over results/ and figures/ (working)
│   └── anonymize_check.sh    # scan for identity leaks (working)
├── src/mq_cenn/              # the package — drop your implementation here
│   ├── core/{kernels,experts,bridge,gate,reliability}.py
│   ├── utils/conformal.py
│   └── MODULE_MAP.md         # what each module holds
├── notebooks/                # your reproduction notebook
├── results/                  # run outputs (CSV) that back the paper's tables
├── figures/                  # generated figures (PNG + vector PDF)
├── data/{raw,processed}/     # datasets (gitignored)
├── tests/                    # unit tests for the gate / scoring / losses
└── paper/                    # TAI_template.tex + references.bib (self-contained)
```

## Installation

```bash
# 1) create an environment (conda shown; venv works too)
conda env create -f environment.yml && conda activate rgd
# install PyTorch for your platform from https://pytorch.org

# 2) install the package + deps
make setup        # == pip install -e . && pip install -r requirements.txt
```

## Data

Six public datasets: **ETTh1, ETTm2, Energy (PJME), ExchangeRate, Jena, AAPL**.
Sources are listed in `scripts/download_data.py`. Chronological 70/15/15 split;
scaling uses training statistics only.

```bash
make data         # fills data/processed/ from data/raw/ (implement per source)
```

Do **not** commit large or redistribution-restricted raw data — commit the
scripts that regenerate it.

## Reproducing the results

```bash
make run          # runs configs/default.yaml -> writes results/*.csv, figures/*
make figures      # regenerate figures from results/
make checksums    # write CHECKSUMS.sha256 over results/ and figures/
```

The full protocol: per-window paired **Wilcoxon** tests with **Holm** correction
inside each pre-registered family, **Cliff's delta** effect sizes, a
**Friedman + Nemenyi** omnibus over 18 dataset×horizon blocks (k = 10 models),
5000-iteration bootstrap CIs, and a divergence rule (`MASE > 3× persistence`).
All of these settings live in `configs/default.yaml`.

## Configuration

`configs/default.yaml` encodes the circuit substrate (6 qubits, 3 layers,
data re-uploading), each teacher's settings (QELM/VQC/QRC/QKRR), the CeNN student
(128 cells, K = 4 steps, symbolic priors), the gate (`r_global` clip, thresholds,
local `σ = 4`, winsorization), the per-variant loss weights, and training
hyperparameters. Change values there rather than in code.

## Citation

```bibtex
@article{anonymous2026reliabilitygated,
  title  = {Bounding Negative Transfer: Reliability-Gated Distillation from Quantum Teachers},
  author = {Anonymous Authors},
  note   = {Under review at IEEE Transactions on Artificial Intelligence},
  year   = {2026}
}
```

Update this (and `CITATION.cff`) with authors and DOI on acceptance.

## License

Released under the [MIT License](LICENSE). The copyright line is anonymized for
review; add the real names on public release.
