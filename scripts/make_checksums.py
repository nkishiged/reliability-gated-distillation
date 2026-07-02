#!/usr/bin/env python3
"""Compute SHA-256 checksums for reproducibility.

Usage:
    python scripts/make_checksums.py results figures
Writes CHECKSUMS.sha256 at the repo root.
"""
import hashlib
import os
import sys


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def main(dirs):
    lines = []
    for d in dirs:
        if not os.path.isdir(d):
            print(f"[skip] {d} (not a directory)")
            continue
        for root, _, files in os.walk(d):
            for name in sorted(files):
                p = os.path.join(root, name)
                lines.append(f"{sha256(p)}  {p}")
    with open("CHECKSUMS.sha256", "w") as f:
        f.write("\n".join(lines) + ("\n" if lines else ""))
    print(f"Wrote CHECKSUMS.sha256 ({len(lines)} files).")


if __name__ == "__main__":
    main(sys.argv[1:] or ["results", "figures"])
