# data/

- `raw/`       original downloads (gitignored — do not commit large/restricted data)
- `processed/` model-ready arrays produced by `scripts/download_data.py` (gitignored)

Commit the *scripts* that regenerate processed data, not the data itself, unless
a dataset's licence explicitly permits redistribution.
