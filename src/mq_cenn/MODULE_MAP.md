# Module map

| File                   | Responsibility (from the paper)                          |
|------------------------|----------------------------------------------------------|
| core/kernels.py        | Shared circuit, observables, fidelity kernel + Nystrom   |
| core/experts.py        | QELM / VQC / QRC / QKRR teacher families                 |
| core/bridge.py         | Distillation targets, composite loss, winsorization      |
| core/gate.py           | Reliability gate: global x local modulation              |
| core/reliability.py    | r_global scoring + regime thresholds                     |
| utils/conformal.py     | Calibration / conformal utilities (if used)              |

Replace each stub with your existing implementation; keep the file names so the
paper's references stay valid.
