# Markdown table of all test cases: G0W0@PBE VBM, CBM, band gap (eV) and wall time (s)
import os
here = os.path.dirname(os.path.abspath(__file__)) + "/.."
codes = ("v7master", "s3")  # current CP2K master, this pull request
def rows(name): return [l.split() for l in open(f"{here}/{name}") if not l.startswith("#")]
edges = {(w[0], int(w[2]), w[1]): (float(w[5]), float(w[6])) for w in rows("band_edges.txt")}
time = {(w[0], int(w[2]), w[1]): w[3] for w in rows("run_times.txt")}
mesh = {(w[0], int(w[1])): w[2] for w in rows("k_meshes.txt")}
print("# All test cases\n\nG₀W₀@PBE valence band maximum (VBM), conduction band minimum (CBM) and their difference (gap) on the band path in eV, wall time in s on one compute node. Old = current CP2K master, new = this pull request. SiC3C is cubic SiC, MoS2_2H is bulk 2H-MoS₂, MoS2_rect is the MoS₂ monolayer in a rectangular cell with two formula units.\n")
print("| material | k mesh | VBM old | VBM new | CBM old | CBM new | gap old | gap new | time old | time new |\n" + "|---"*10 + "|")
for m, n in sorted(mesh, key=lambda x: (x[0].lower(), x[1])):
    cells = [m, mesh[m, n]]
    for i in range(3):
        for c in codes:
            e = edges.get((m, n, c))
            cells.append("SCF not converged" if e is None else "%.3f" % (e[i] if i < 2 else e[1] - e[0]))
    print("| " + " | ".join(cells + [time.get((m, n, c), "–") for c in codes]) + " |")
