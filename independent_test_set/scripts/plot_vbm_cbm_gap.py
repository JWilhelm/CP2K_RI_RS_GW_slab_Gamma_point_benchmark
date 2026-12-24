# G0W0@PBE VBM, CBM and band gap against the k mesh: mean and largest absolute difference from the densest mesh of
# pull request 7161 (18x18 for monolayers, N = 8 for bulk crystals)
import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
here = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9, "mathtext.fontset": "custom",
                     "mathtext.it": "Liberation Sans:italic", "mathtext.rm": "Liberation Sans"})
code_name = {"m7": "old", "v7master": "old", "fx": "new", "s3": "new"}
d = {}
for f in (here + "/../../refined_mesh_of_G/band_edges.txt", here + "/../band_edges.txt"):
    for l in open(f):
        if l.startswith("#"): continue
        w = l.split(); v, c = 1e3*float(w[5]), 1e3*float(w[6])
        d.setdefault((code_name[w[1]], w[0]), {})[int(w[2])] = {"VBM": v, "CBM": c, "band gap": c - v}
separate = {"graphene", "MoS2_rect", "TiO2", "MoS2_2H"}
bulk = "si mgo C BN SiC3C GaAs Ge LiF NaCl AlN".split()
slabs = sorted({m for _, m in d} - set(bulk) - separate)
assert len(slabs) == 21
fig, axs = plt.subplots(2, 3, figsize=(7.2, 5.4), sharey="row")
panels = (("21 monolayers", slabs, (6, 7, 8, 9, 12), 18, r"$N$ of the $N$×$N$ k mesh", 120, 20),
          ("10 crystals", bulk, (4, 5, 6, 7), 8, r"$N$ of the $N$×$N$×$N$ k mesh*", 300, 50))
for r, (name, mats, meshes, dense, xlabel, top, step) in enumerate(panels):
    for i, q in enumerate(("VBM", "CBM", "band gap")):
        ax = axs[r, i]
        for code, colour, marker, label in (("old", "tab:red", "s", "current CP2K master"), ("new", "tab:blue", "o", "this pull request")):
            dev = {n: {m: abs(d[code, m][n][q] - d["new", m][dense][q]) for m in mats} for n in meshes}
            for n in meshes:
                worst = max(dev[n], key=dev[n].get)
                print(f"{name:14s}{q:9s}{code} N={n:2d} mean {sum(dev[n].values())/len(mats):6.1f} largest {dev[n][worst]:6.0f} {worst}")
            ax.plot(meshes, [sum(dev[n].values())/len(mats) for n in meshes], color=colour, marker=marker, ms=3.5, lw=1.2, label=label + ", mean")
            ax.plot(meshes, [max(dev[n].values()) for n in meshes], color=colour, marker=marker, ms=3.5, mfc="white", lw=0.9, ls="--", label=label + ", largest")
        ax.set_title(f"({'abcdef'[3*r + i]}) {q}, {name}", loc="left", fontsize=9)
        ax.set_ylim(0, top); ax.xaxis.set_major_locator(MultipleLocator(1))
        ax.yaxis.set_major_locator(MultipleLocator(step)); ax.yaxis.set_minor_locator(MultipleLocator(step/2))
        ax.grid(True, color="0.85", linewidth=0.5); ax.grid(True, which="minor", color="0.94", linewidth=0.3); ax.set_axisbelow(True)
        ax.set_xlabel(xlabel)
    axs[r, 0].set_ylabel(f"Absolute difference from this\npull request at $N$ = {dense} (meV)")
axs[0, 0].legend(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, fontsize=7, loc="upper right")
fig.text(0.995, 0.006, "* AlN: fewer k points along $c$", ha="right", fontsize=7)
fig.tight_layout(pad=0.5, rect=(0, 0.02, 1, 1))
for e in ("png", "pdf"): fig.savefig(f"{here}/../fig_vbm_cbm_gap_vs_kmesh.{e}", dpi=250)
for m in sorted(separate):
    for code in ("old", "new"):
        print(m, code, {n: tuple(round(d[code, m][n][q]) for q in ("VBM", "CBM", "band gap")) for n in sorted(d[code, m])})
print("old minus new at 18x18, gap, largest:", max((abs(d["old", m][18]["band gap"] - d["new", m][18]["band gap"]), m) for m in slabs))
print("odd bulk meshes, old minus new, largest edge difference:", max((abs(d["old", m][n][q] - d["new", m][n][q]), m, n, q) for m in bulk for n in (5, 7) for q in ("VBM", "CBM")))
