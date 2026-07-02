#!/usr/bin/env python3
"""Fetch / prepare the six benchmark datasets.

This is a TEMPLATE. Implement the download + preprocessing for each dataset,
or drop raw files under data/raw/ manually and write the processing here.

Sources:
  ETTh1, ETTm2   Electricity Transformer Temperature (Informer)
                 https://github.com/zhouhaoyi/ETDataset
  ExchangeRate   LSTNet multivariate benchmark
                 https://github.com/laiguokun/multivariate-time-series-data
  Jena           Jena climate dataset (Max Planck Institute for Biogeochemistry)
                 https://www.bgc-jena.mpg.de/wetter/
  Energy (PJME)  PJM hourly energy consumption (Kaggle)
  AAPL           Apple daily prices -> log-returns (your source)

Do NOT commit large or redistribution-restricted raw data. Commit a script that
reproduces data/processed/ from data/raw/ instead.
"""
import os

RAW = os.path.join("data", "raw")
PROCESSED = os.path.join("data", "processed")


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(PROCESSED, exist_ok=True)
    print("TODO: implement per-dataset download + preprocessing (see docstring).")


if __name__ == "__main__":
    main()
