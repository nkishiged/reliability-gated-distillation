"""Quantum teacher families ("experts").

Expected contents:
  - QELM  (fixed random circuit + ridge readout)
  - VQC   (trained circuit params + linear head, Adam)
  - QRC   (quantum reservoir, T steps, ridge readout)
  - QKRR  (quantum-kernel ridge regression, Nystrom)

# TODO: paste your implementation from your local mq_cenn/core/experts.py
"""
