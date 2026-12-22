# G0W0 gap against the k mesh for the sixteen monolayers: current CP2K master (m7) and this pull request (fx)
import os, re
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9, "mathtext.fontset": "custom",
                     "mathtext.it": "Liberation Sans:italic", "mathtext.rm": "Liberation Sans"})
here = os.path.dirname(os.path.abspath(__file__)) + "/.."
d = {}
for l in open(here + "/gaps.txt"):
    w = l.split()
    if len(w) > 2 and not w[0].endswith("30"):
        d[w[0], w[1]] = {int(x.split(":")[0]): float(x.split(":")[1]) for x in w[2:]}
order = "MoS2 MoSe2 MoTe2 WS2 WSe2 WTe2 SnS2 SnSe2 HfS2 HfSe2 ZrS2 ZrSe2 PtS2 PtSe2 SiC hBN".split()
fig, axs = plt.subplots(4, 4, figsize=(7.2, 7.4), sharex=True, sharey=True)
for i, (s, ax) in enumerate(zip(order, axs.flat)):
    ref = d[s, "fx"][18]
    for t, c, m, lab in (("m7", "tab:red", "s", "current CP2K master"), ("fx", "tab:blue", "o", "this pull request")):
        n = sorted(x for x in d[s, t] if x >= 6)
        ax.plot(n, [1e3 * (d[s, t][x] - ref) for x in n], color=c, marker=m, ms=3, lw=1, label=lab)
    ax.set_title(f"({'abcdefghijklmnop'[i]}) " + re.sub(r"(\d)", r"$_\1$", s) + f", {ref:.2f} eV", fontsize=9, loc="left")
    ax.xaxis.set_major_locator(MultipleLocator(5)); ax.xaxis.set_minor_locator(MultipleLocator(1))
    ax.yaxis.set_major_locator(MultipleLocator(50)); ax.yaxis.set_minor_locator(MultipleLocator(10))
    ax.grid(True, color="0.85", linewidth=0.5); ax.grid(True, which="minor", color="0.94", linewidth=0.3); ax.set_axisbelow(True)
axs[0, 0].legend(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, fontsize=7, loc="lower right")
fig.supxlabel(r"$N$ of the $N$×$N$×1 k mesh", fontsize=9)
fig.supylabel(r"G$_0$W$_0$ gap relative to the gap of this pull request at $N$ = 18 (meV)", fontsize=9)
fig.tight_layout(pad=0.6)
for e in ("png", "pdf"): fig.savefig(f"{here}/fig_gap_vs_kmesh_16_monolayers.{e}", dpi=200)
