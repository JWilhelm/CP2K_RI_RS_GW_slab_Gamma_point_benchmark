"""Markdown table of all test cases from results.csv: Hartree-Fock energy of the highest occupied band at Gamma
and G0W0 indirect gap, current CP2K master ('pr') and this pull request ('fix'), for every slab and k mesh."""
import csv
import sys
from collections import defaultdict

names = {"h2": "H₂ monolayer", "h2bi": "H₂ bilayer", "hbn": "hBN monolayer", "mos2": "MoS₂ monolayer"}
data = defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1])):
    data[(r["system"], int(r["N"]))][r["code"]] = (r["HF_VBM_Gamma_eV"], r["G0W0_gap_eV"])
print("| system | *N*×*N*×1 | HF VBM at Γ, current CP2K master (eV) | HF VBM at Γ, pull request (eV) "
      "| G₀W₀ gap, current CP2K master (eV) | G₀W₀ gap, pull request (eV) |")
print("|---|---|---|---|---|---|")
for s in names:
    for n in sorted(n for (t, n) in data if t == s):
        v = data[(s, n)]
        if "current_cp2k_master" not in v or "pull_request" not in v:
            continue
        print(f"| {names[s]} | {n} | {float(v["current_cp2k_master"][0]):.3f} | {float(v["pull_request"][0]):.3f} | {v["current_cp2k_master"][1]} | {v["pull_request"][1]} |")
