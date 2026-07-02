"""The reliability gate (central contribution).

Expected contents:
  - global reliability score r_global from validation MASE vs persistence,
    clipped to [0.05, 1.0];
  - local per-batch gate g_local (fraction of teacher targets within +/- sigma);
  - modulation of the distillation terms by g_global * g_local.

# TODO: paste your implementation from your local mq_cenn/core/gate.py
"""
