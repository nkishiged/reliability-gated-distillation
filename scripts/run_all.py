#!/usr/bin/env python3
"""Reproduce the full benchmark from a config file.

Template entry point. Wire this to your mq_cenn package:
  1. load config
  2. for each seed x dataset x horizon: fit teachers, train CeNN variants
  3. run statistics (Wilcoxon/Holm/Cliff's delta, Friedman/Nemenyi, bootstrap)
  4. write results/*.csv and figures/*
"""
import argparse

import yaml


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default="configs/default.yaml")
    args = ap.parse_args()
    with open(args.config) as f:
        cfg = yaml.safe_load(f)
    print(f"Loaded config '{args.config}' with sections: {list(cfg)}")
    print("TODO: call your mq_cenn pipeline here.")


if __name__ == "__main__":
    main()
