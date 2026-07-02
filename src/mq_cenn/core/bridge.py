"""Teacher<->student bridge: distillation targets and observable emulation.

Expected contents:
  - assembling teacher predictions/observables into distillation targets;
  - the composite loss (pred + gated[distill + obs + spec + acf] + smooth + stab);
  - winsorization of teacher targets to +/- sigma.

# TODO: paste your implementation from your local mq_cenn/core/bridge.py
"""
