"""Hartree-Fock energy of the highest occupied band at Gamma of four 2D slabs against the Gamma-centred
N x N x 1 k mesh: current CP2K master and this pull request. Reads results.csv
(columns: system, code, N, HF VBM at Gamma in eV, G0W0 gap in eV; code current_cp2k_master or pull_request)."""
import csv
import sys
from collections import defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

d = sys.argv[1]
data = defaultdict(dict)
for r in csv.DictReader(open(f"{d}/results.csv")):
    data[(r["system"], r["code"])][int(r["N"])] = float(r["HF_VBM_Gamma_eV"])

plt.rcParams.update({"font.size": 8, "mathtext.fontset": "dejavusans"})
panels = [("h2", r"H$_2$ monolayer", 50, (-210, 100)), ("h2bi", r"H$_2$ bilayer", 20, (-85, 75)),
          ("hbn", "hBN monolayer", 20, (-20, 100)), ("mos2", r"MoS$_2$ monolayer", 20, (-70, 130))]
style = {"current_cp2k_master": dict(ls="--", marker="o", mfc="white", color="C3", label="current CP2K master"),
         "pull_request": dict(ls="-", marker="s", color="C0", label="this pull request")}
fig, axes = plt.subplots(2, 2, figsize=(7.0, 4.6))
for ax, (s, title, major, ylim), lab in zip(axes.flat, panels, "abcd"):
    n_ref = max(data[(s, "pull_request")])
    e_ref = data[(s, "pull_request")][n_ref]
    for c, st in style.items():
        ns = sorted(n for n in data[(s, c)] if n >= 5)
        ax.plot(ns, [1000 * (data[(s, c)][n] - e_ref) for n in ns], lw=1, ms=3, **st)
    ax.set_xlim(4, 34)
    ax.xaxis.set_major_locator(MultipleLocator(5))
    ax.xaxis.set_minor_locator(MultipleLocator(1))
    ax.yaxis.set_major_locator(MultipleLocator(major))
    ax.yaxis.set_minor_locator(MultipleLocator(5 if major == 20 else 10))
    ax.set_ylim(*ylim)
    ax.grid(True, which="major", color="0.85", linewidth=0.5)
    ax.grid(True, which="minor", color="0.93", linewidth=0.4)
    ax.set_axisbelow(True)
    ax.set_xlabel(r"$k$ mesh $N$ ($N\times N\times 1$)")
    ax.set_ylabel(r"$E_\mathrm{HF}^\mathrm{VBM}(\Gamma) - E_\mathrm{ref}$ (meV)")
    ax.text(0.02, 0.97, f"({lab}) {title}", transform=ax.transAxes, va="top", ha="left")
    ax.legend(loc="upper right", frameon=True, fancybox=False, edgecolor="black", facecolor="white",
              framealpha=1, fontsize=7)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(f"{d}/fig_slab_hf_vbm_vs_kmesh.{ext}", dpi=200)
