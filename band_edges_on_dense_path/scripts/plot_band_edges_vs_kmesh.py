"""G0W0@PBE VBM, CBM, gap and HF@PBE VBM, CBM vs k mesh N of 16 2D materials (N x N x 1) and of Si and MgO (N x N x N):
current CP2K master vs this pull request. Band edges on the dense band-structure path, the same k points for every N.
Reads results.txt (from collect.py) next to this script, writes fig_<quantity>_vs_kmesh.png/pdf."""
import math, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

here = sys.path[0]
plt.rcParams.update({"font.size": 8, "mathtext.fontset": "dejavusans"})
column = {"vbm": 3, "cbm": 4, "gap": 5, "hf_vbm": 6, "hf_cbm": 7}
label = {"vbm": r"$E_\mathrm{VBM}$", "cbm": r"$E_\mathrm{CBM}$", "gap": r"$E_\mathrm{gap}$",
         "hf_vbm": r"$E_\mathrm{VBM}^\mathrm{HF}$", "hf_cbm": r"$E_\mathrm{CBM}^\mathrm{HF}$"}
data = {}
for line in open(f"{here}/results.txt"):
    f = line.split()
    if f and not f[0].startswith("#") and f[2].isdigit():
        data.setdefault((f[0], f[1]), {})[int(f[2])] = [float(x) for x in f[3:]]
title = {"MoS2": "MoS$_2$", "MoSe2": "MoSe$_2$", "MoTe2": "MoTe$_2$", "WS2": "WS$_2$", "WSe2": "WSe$_2$",
         "WTe2": "WTe$_2$", "SnS2": "SnS$_2$", "SnSe2": "SnSe$_2$", "HfS2": "HfS$_2$", "HfSe2": "HfSe$_2$",
         "ZrS2": "ZrS$_2$", "ZrSe2": "ZrSe$_2$", "PtS2": "PtS$_2$", "PtSe2": "PtSe$_2$", "hBN": "hBN", "SiC": "SiC",
         "si": "Si (bulk)", "mgo": "MgO (bulk)"}
style = {"m2": dict(ls="--", marker="o", mfc="white", color="C3", label="current CP2K master"),
         "f2": dict(ls="-", marker="s", color="C0", label="this pull request")}
for q, col in column.items():
    ncol, nrow = 4, 5
    fig, axes = plt.subplots(nrow, ncol, figsize=(7.0, 1.55 * nrow), squeeze=False)
    for i, m in enumerate(title):
        ax = axes[i // ncol, i % ncol]
        vals = [v[col - 3] for c in style for v in data.get((m, c), {}).values()]
        if not vals:
            ax.text(0.5, 0.5, f"{title[m]}: running", transform=ax.transAxes, ha="center", fontsize=7)
            ax.set_xticks([]); ax.set_yticks([])
            continue
        ref = math.floor(10 * min(vals)) / 10
        for c in style:
            ser = data.get((m, c))
            if ser:
                ns = sorted(ser)
                ax.plot(ns, [1000 * (ser[n][col - 3] - ref) for n in ns], lw=1, ms=3, **style[c])
        lo, hi = 1000 * (min(vals) - ref), 1000 * (max(vals) - ref)
        span = max(hi - lo, 4.0)
        step, minor = next((st, mi) for lim, st, mi in
                           ((8, 2, 1), (20, 5, 1), (40, 10, 5), (100, 20, 10), (200, 50, 10), (400, 100, 50), (1000, 200, 100),
                            (1e9, 500, 100))
                           if span < lim)
        ax.yaxis.set_major_locator(MultipleLocator(step))
        ax.yaxis.set_minor_locator(MultipleLocator(minor))
        ax.xaxis.set_major_locator(MultipleLocator(2))
        ax.xaxis.set_minor_locator(MultipleLocator(1))
        ns_all = [n for c in style for n in data.get((m, c), {})]
        nmin, nmax = min(ns_all), max(ns_all)
        ax.set_xlim(nmin - 0.5, nmax + 0.5)
        ax.set_ylim(lo - 0.15 * span, hi + 0.45 * span)
        ax.set_ylabel(rf"{label[q]} $-$ ({ref:.1f} eV) (meV)", fontsize=6.5)
        if i >= len(title) - ncol:
            ax.set_xlabel(r"$k$ mesh $N$ ($N\times N\times N$)" if m in ("si", "mgo") else
                          r"$k$ mesh $N$ ($N\times N\times 1$)", fontsize=7)
        ax.grid(True, which="major", color="0.85", linewidth=0.5)
        ax.grid(True, which="minor", color="0.93", linewidth=0.4)
        ax.set_axisbelow(True)
        ax.text(0.04, 0.95, f"({chr(97 + i)}) {title[m]}", transform=ax.transAxes, va="top", fontsize=7)
    for ax in axes.flat[len(title):]:
        ax.axis("off")
    handles, labels = next(((h, l) for a in axes.flat for h, l in [a.get_legend_handles_labels()] if h), ([], []))
    fig.legend(handles, labels, loc="upper center", ncol=2, frameon=True, fancybox=False, edgecolor="black",
               facecolor="white", framealpha=1)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.25 / nrow))
    for ext in ("pdf", "png"):
        fig.savefig(f"{here}/fig_{q}_vs_kmesh.{ext}", dpi=200)
