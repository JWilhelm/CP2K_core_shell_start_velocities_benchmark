#!/usr/bin/env python3
"""Make the outputs of the 1 ps runs small: of the energies keep the first 20 steps and then every 10th step."""
import pathlib

for path in pathlib.Path(".").glob("results_*/long_1_ranks/*/run-1.*ener"):
    lines = path.read_text().splitlines()
    path.write_text("\n".join([lines[0]] + [l for l in lines[1:] if int(l.split()[0]) <= 20 or int(l.split()[0]) % 10 == 0]) + "\n")
