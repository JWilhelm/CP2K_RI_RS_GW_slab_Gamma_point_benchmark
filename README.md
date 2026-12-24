# Γ-point correction of periodic RI-RS G₀W₀ in CP2K for 2D slabs: convergence with the k mesh

## Current benchmark: G on a finer k mesh (23 Dec 2026)

This section belongs to the current version of https://github.com/cp2k/cp2k/pull/7161. RI-RS GW runs on a Γ-centred k mesh, the Green's function G uses twice as many k points per periodic direction (slabs always, 3D only in the self-energy and only if the band path has points off the mesh), and for slabs *W*(***q*** = 0) is estimated from ***q*** points close to Γ while the Γ-point model is integrated over the Brillouin zone.

![](refined_mesh_of_G/fig_gap_vs_kmesh_16_monolayers.png)

The test set is the one of the section below: 16 monolayers (periodic in x and y, so the k mesh is *N*×*N*) and bulk Si and MgO, same inputs. Absolute difference between the G₀W₀ gap on *N*×*N* and on 18×18 (same code), over all 16 monolayers, in meV:

| *N* | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| current CP2K master, mean | 77 | 64 | 28 | 21 | 12 | 14 | 6 | 7 | 1 | 4 | 0 | 3 |
| current CP2K master, largest | 115 | 110 | 58 | 48 | 29 | 42 | 13 | 34 | 6 | 29 | 1 | 22 |
| this pull request, mean | 7 | 6 | 4 | 3 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| this pull request, largest | 19 | 17 | 12 | 8 | 6 | 4 | 4 | 2 | 2 | 1 | 1 | 1 |

On 18×18 the gaps of both codes agree within 6 meV. All 208 runs of the monolayers (16 materials, *N* = 6 to 18) finished.

The valence band maximum (VBM) and the conduction band minimum (CBM) converge in the same way. Absolute difference from 18×18 (same code), mean / largest over the 16 monolayers, in meV:

| *N* | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VBM, current CP2K master | 42 / 71 | 35 / 55 | 16 / 37 | 11 / 23 | 6 / 19 | 7 / 12 | 3 / 9 | 4 / 9 | 1 / 4 | 1 / 8 | 0 / 1 | 1 / 6 |
| VBM, this pull request | 3 / 12 | 4 / 9 | 2 / 7 | 2 / 4 | 1 / 3 | 1 / 2 | 0 / 2 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 0 | 0 / 1 |
| CBM, current CP2K master | 36 / 60 | 31 / 55 | 13 / 23 | 10 / 32 | 6 / 11 | 7 / 30 | 3 / 6 | 4 / 25 | 1 / 2 | 3 / 21 | 0 / 1 | 2 / 16 |
| CBM, this pull request | 4 / 14 | 3 / 8 | 2 / 5 | 1 / 4 | 1 / 3 | 1 / 2 | 0 / 2 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 |

![](refined_mesh_of_G/fig_VBM_vs_kmesh_16_monolayers.png)

![](refined_mesh_of_G/fig_CBM_vs_kmesh_16_monolayers.png)

Bulk: indirect G₀W₀ gap (eV) as printed by CP2K, *N*×*N*×*N* k mesh. All 10 runs finished.

| *N* | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| MgO, current CP2K master | 7.213 | 7.455 | 7.404 | 7.455 | 7.441 |
| MgO, this pull request | 7.456 | 7.455 | 7.457 | 7.455 | 7.455 |
| Si, current CP2K master | 0.904 | 1.075 | 1.032 | 1.078 | 1.063 |
| Si, this pull request | 1.113 | 1.073 | 1.084 | 1.077 | 1.080 |

The run times in the outputs come from different nodes and cannot be compared directly.

Files in `refined_mesh_of_G/`: `gaps.txt` (material, code, then *N*:gap in eV; `m7` = current CP2K master, `p7` = earlier version of this pull request, `fx` = this pull request; `hBNz30` = hBN with 30 Å cell height; computed from the band energies rounded to 1 meV, so a value can differ by 1 meV from the gap CP2K prints), `runs.tar.xz` (input, output and band structure of all `fx` runs; `si/fxn` repeats Si on *N* = 7 and 8 on a whole compute node, with the same gaps), `band_edges.txt` (VBM and CBM of SCF and G₀W₀), `scripts/` (evaluation of the band edges and figures). The runs of `m7` and `p7` are in `band_edges_on_dense_path/runs.tar.xz`.

## Independent test set: ten more crystals and seven more monolayers (24 Dec 2026)

This section belongs to the current version of https://github.com/cp2k/cp2k/pull/7161. The test set was fixed before the runs: ten crystals (C, BN, cubic SiC, GaAs, Ge, LiF, NaCl, AlN, TiO₂, bulk 2H-MoS₂) and seven monolayers (GaSe, InSe, MoSSe, graphene, phosphorene, PbO, and MoS₂ in a rectangular cell with two formula units; periodic in x and y, so the k mesh is *N*×*N*). G₀W₀@PBE with aug-DZVP-MOLOPT-GTH tier-2 basis sets and GTH pseudopotentials. The lattice constants are close to experiment or PBE and the internal coordinates are approximate, because only the convergence with the k mesh is tested.

There are 182 runs (91 k meshes, each with the current CP2K master and with this pull request); 180 finished. For graphene on 9×9 the SCF did not converge with either code.

![](independent_test_set/fig_vbm_cbm_gap_vs_kmesh.png)

The figure combines both test sets. Top row: 21 monolayers, the 16 of the sections above and GaSe, InSe, MoSSe, phosphorene and PbO. Bottom row: 10 crystals, Si and MgO of the sections above and C, BN, SiC, GaAs, Ge, LiF, NaCl and AlN (AlN has fewer k points along c). Red is the current CP2K master, blue this pull request; solid lines are the mean, dashed lines the largest absolute difference. In contrast to the tables above, the reference is the densest mesh of this pull request for both codes: 18×18 for the monolayers, *N* = 8 for the crystals.

The valence band maximum (VBM) and the conduction band minimum (CBM), taken as the extrema along the band path, also converge quickly; their differences are generally smaller than those of the gap. The crystals have *N*×*N*×*N* k meshes, only AlN has 4×4×3, 5×5×3, 6×6×4, 7×7×4 and 8×8×5. Largest (mean) absolute difference from the densest mesh of this pull request, in meV:

| k mesh | code | VBM | CBM | gap |
|---|---|---|---|---|
| 21 monolayers, 6×6 | current CP2K master | 71 (35) | 60 (36) | 115 (70) |
| | this pull request | 12 (3) | 14 (4) | 19 (6) |
| 21 monolayers, 12×12 | current CP2K master | 9 (3) | 8 (3) | 13 (5) |
| | this pull request | 2 (0.5) | 2 (0.5) | 4 (1) |
| 10 crystals, N = 4 | current CP2K master | 168 (92) | 139 (82) | 283 (174) |
| | this pull request | 47 (13) | 57 (18) | 104 (26) |
| 10 crystals, N = 5 | current CP2K master | 24 (10) | 27 (11) | 34 (12) |
| | this pull request | 24 (10) | 35 (11) | 36 (13) |
| 10 crystals, N = 6 | current CP2K master | 42 (19) | 34 (20) | 66 (39) |
| | this pull request | 10 (2) | 11 (3) | 21 (4) |

In 3D the largest improvements are on even meshes: meshes with only odd numbers of k points already contain Γ, and both codes give nearly the same there. The largest gap difference of this pull request at *N* = 4 and *N* = 6 is that of Ge.

Four materials are not in the figure, because they have other meshes or no gap. They are all in the table of all test cases.

- TiO₂, gap on 4×4×6 / 6×6×9: 3.352 / 3.356 eV with the current CP2K master, 3.354 / 3.355 eV with this pull request.
- Bulk 2H-MoS₂, gap on 6×6×2 / 7×7×2 / 12×12×3: 1.236 / 1.200 / 1.245 eV with the current CP2K master, 1.240 / 1.243 / 1.245 eV with this pull request.
- MoS₂ monolayer in the rectangular cell, gap on 6×3 / 18×9: 2.375 / 2.419 eV with the current CP2K master, 2.429 / 2.417 eV with this pull request.
- Graphene has no gap. Its G₀W₀ band edges at the Dirac point are not converged with either code: CBM minus VBM varies between -0.35 and 0.17 eV on 6×6 to 12×12; on 18×18 it is -0.024 eV with the current CP2K master and 0.042 eV with this pull request.

Run times of this pull request relative to the current CP2K master. Measured on the same node: WTe₂ 1.2 (6×6), 1.5 (12×12) and 1.4 (18×18); Si 398 → 500 s on 4×4×4 (1.3) and 466 → 755 s on 6×6×6 (1.6). The runs of this test set used whole compute nodes of the same type, but not the same node: the ratio is between 0.6 and 2 for most runs. It is larger for small-cell semiconductors on dense meshes and for 2H-MoS₂: up to 3.2 (Ge on 8×8×8, 41 → 133 s) and 3.1 (2H-MoS₂ on 12×12×3, 617 → 1927 s). Ratios of 2 or more also occur for GaAs on 7×7×7 and 8×8×8 (2.1), NaCl on 8×8×8 (2.1), Ge on 6×6×6 and 7×7×7 (2.3 and 2.4) and 2H-MoS₂ on 7×7×2 to 9×9×2 (2.0 to 2.5).

Files in `independent_test_set/`: `band_edges.txt` (material, code, *N*, then VBM and CBM of SCF and G₀W₀; `v7master` = current CP2K master of 21 Dec 2026, `s3` = this pull request), `run_times.txt`, `k_meshes.txt`, `table_of_all_test_cases.md`, `fig_vbm_cbm_gap_vs_kmesh.png` and `.pdf`, `runs.tar.xz` (input, output and band structure of all 182 runs; user names, node names and paths replaced), `scripts/` (`make_inputs.py`, `table_of_all_test_cases.py`, `plot_vbm_cbm_gap.py`).

## Earlier version of the pull request: band edges on a dense band path (21 Dec 2026)

This section describes an earlier version of https://github.com/cp2k/cp2k/pull/7161 (Γ-centred mesh only), called "this pull request" in this section. It changed one thing: RI-RS GW with k-points runs on the Γ-centred k mesh of the size of the SCF mesh. Before, it ran on the SCF mesh itself; an even Monkhorst-Pack mesh is shifted and does not contain ***q*** = 0, where *V*(***q***) and *W*(***q***) are singular, and the Γ-point model can treat this singularity only when ***q*** = 0 is a mesh point. So band energies alternated between even and odd *N*, in 2D and in 3D. RI-RS RPA keeps the SCF mesh, and tensor-based GW is not affected.

The slab Γ-point model with the charges of the RI-fitted densities and *V*(***q*** = 0) used in full, a part of earlier versions of this pull request, is in the current CP2K master since https://github.com/cp2k/cp2k/pull/7185.

Why the earlier figures of this repository (folder `2d_materials/`, unchanged) jumped: there, the band edges were the extrema over the band path and also over the *N*×*N* mesh points. Extrema that lie off the symmetry points were hit by some meshes only: the valence band maximum of SnS₂ and SnSe₂ on a ring along Γ-M, the conduction band minimum of PtS₂ and PtSe₂ along Γ-M, and the Hartree-Fock valence band of ZrSe₂ and HfSe₂ with its maximum next to Γ. This is an effect of the evaluation, not of the self-energy. Now the band edges are read from a dense band path only (24 points per segment, Γ-M-K-Γ in 2D, L-Γ-X in 3D), the same k points for every *N*.

### Test set and code versions

- Fixed before the runs: the 16 monolayers MoS₂, MoSe₂, MoTe₂, WS₂, WSe₂, WTe₂, SnS₂, SnSe₂, HfS₂, HfSe₂, ZrS₂, ZrSe₂, PtS₂, PtSe₂, hBN and SiC on *N*×*N* with *N* = 6, ..., 18, and bulk Si and MgO on *N*×*N*×*N* with *N* = 4, ..., 8.
- G₀W₀@PBE, aug-DZVP-MOLOPT-GTH tier-2 basis sets, GTH pseudopotentials.
- Every mesh with both codes: (16 × 13 + 2 × 5) × 2 = 436 runs. All 436 finished, and no result was removed.
- "Current CP2K master" (code `m7`): CP2K built from the current CP2K master, which includes #7185.
- "This pull request" (code `p7`): the current CP2K master with this pull request on top.

Two checks of the runs:

- On odd *N* both codes give identical band edges in all runs (largest difference 0 meV), as expected: an odd Monkhorst-Pack mesh is Γ-centred already.
- The band edges of this pull request agree within 1 meV, in all runs, with those of its earlier version, which contained the slab Γ-point model itself. So the slab Γ-point model of #7185 gives the same numbers.

### Results

![](band_edges_on_dense_path/fig_hf_vbm_vs_kmesh.png)

With this pull request the even/odd alternation of the Hartree-Fock band edges (*ε*_PBE + Σˣ − *v*_xc, no Σᶜ) that the missing ***q*** = 0 caused is gone. What remains at small *N* depends on whether the mesh contains the k point of the band edge. A Γ-centred mesh contains K when *N* is a multiple of 3 and M when *N* is even; the shifted even meshes of the current CP2K master contain neither. So where the band edges lie at K or M (Mo and W dichalcogenides: K; hBN: K; SiC: valence band maximum at K, conduction band minimum at M), the curves of this pull request are jagged at small *N* on even *N* too. Meshes that contain the k point of the band edge converge fast: the Hartree-Fock valence band maximum of MoS₂ is −6.422, −6.419, −6.419 and −6.420 eV on *N* = 9, 12, 15 and 18. On meshes without it, the band edge is interpolated between mesh points and approaches from above (MoS₂, *N* = 7, 8, 10, 11: −6.316, −6.364, −6.388, −6.406 eV).

Which code is closer to the converged value is counted by `scripts/count_closer_to_converged.py`: the converged value is the mean of both codes on the two largest *N*, the distance is the mean absolute deviation over *N* = 6 to 13 in 2D and *N* = 4 to 6 in 3D, and a difference of the two distances below 2 meV counts as equal.

| Quantity | this pull request closer | current CP2K master closer | equal |
|---|---|---|---|
| Hartree-Fock valence band maximum | 15 of 18 | 1 (PtS₂) | 2 (PtSe₂, WTe₂) |
| Hartree-Fock conduction band minimum | 15 of 18 | 3 (PtS₂, PtSe₂, hBN) | 0 |
| G₀W₀ gap | 4 (SiC, hBN, MgO, Si) | 6 (MoSe₂, MoTe₂, PtS₂, PtSe₂, SnSe₂, ZrSe₂) | 8 |

![](band_edges_on_dense_path/fig_gap_vs_kmesh.png)

In the G₀W₀ gap the even/odd alternation caused by the missing ***q*** = 0 is gone as well (in Si a rest of a few meV), but the gap does not converge faster in every material; where the current CP2K master is closer, the mean distances differ by 2 to 13 meV. On the odd meshes nothing changes. For the even meshes we attribute this to a cancellation: with the current CP2K master the errors of Σˣ and Σᶜ have opposite sign and cancel in part. With this pull request Σˣ converges smoothly on even meshes too, and the slow convergence of Σᶜ remains (*W*(***q*** = 0) is an average over the neighbouring mesh points, not changed by this pull request), so the gap of most materials approaches its converged value from below (not hBN and Si, whose gap comes from above). In the Mo and W monolayers and in SiC the gap also depends at small *N* on whether K or M is a mesh point.

Further figures: [G₀W₀ valence band maximum](band_edges_on_dense_path/fig_vbm_vs_kmesh.png), [G₀W₀ conduction band minimum](band_edges_on_dense_path/fig_cbm_vs_kmesh.png), [Hartree-Fock conduction band minimum](band_edges_on_dense_path/fig_hf_cbm_vs_kmesh.png).

### Metal check

The metal of regtest 18 of `QS/regtest-gw-realspace-kp` (H at finite electronic temperature) on *N*×*N*×*N*; lowest Hartree-Fock energy of the metallic band in eV:

| *N* | 4 | 5 | 6 | 7 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| current CP2K master | −2.206 | −3.478 | −3.044 | −3.510 | −3.208 | −3.345 | −3.428 |
| this pull request | −3.563 | −3.478 | −3.478 | −3.510 | −3.524 | −3.552 | −3.569 |

Odd *N* gives identical values with both codes; the even meshes of the current CP2K master miss Γ, where the metallic band has its minimum.

### Files in `band_edges_on_dense_path/`

| File | Content |
|---|---|
| `results.txt` | material, code (`m7` = current CP2K master, `p7` = this pull request), *N*, G₀W₀ valence band maximum, conduction band minimum and gap, Hartree-Fock valence band maximum and conduction band minimum, in eV, of all 436 runs |
| `fig_gap_vs_kmesh.png`, `fig_vbm_vs_kmesh.png`, `fig_cbm_vs_kmesh.png`, `fig_hf_vbm_vs_kmesh.png`, `fig_hf_cbm_vs_kmesh.png` | the five energies against *N* for all 18 materials |
| `inputs/<material>_template.inp` | input of each material with `KMESH` as placeholder for *N* |
| `scripts/` | `run_farm.sh` and `run_list.sh` run the meshes, `collect_band_edges_on_path.py` writes `results.txt`, `plot_band_edges_vs_kmesh.py` draws the figures, `count_closer_to_converged.py` counts which code is closer to the converged value |
| `runs.tar.xz` | input (`gw.inp`), output (`gw.out`) and band structure (`bandstructure_SCF_and_G0W0`) of each of the 436 runs: 1308 files |
| `metal_check/results.txt` | code (`master` = current CP2K master, `pr` = this pull request), *N*, plasma frequency in eV, lowest Hartree-Fock energy of the metallic band in eV |

## Earlier benchmark: first version of the pull request

The rest of this README describes the earlier benchmark of the first version of the pull request (slab charges and *V*(***q*** = 0) only, band edges also taken on the mesh points); its files are unchanged.

This repository contains all inputs, outputs and scripts of the benchmark for a CP2K pull request that changes the Γ-point (*q* → 0) correction of periodic RI-RS G₀W₀ with k-points (`&PROPERTIES &BANDSTRUCTURE &GW` with `&RI_RS`) for 2D slabs (`PERIODIC XY`). The pull request builds on https://github.com/cp2k/cp2k/pull/7104, which introduced a periodic Gaussian model for this correction. The benchmark tests how the exchange self-energy Σˣ of four slabs depends on the k mesh *N*×*N*, with the current CP2K master and with the pull request. A second test set of sixteen 2D materials with realistic settings (section "Sixteen 2D materials with realistic settings") compares the Hartree-Fock and G₀W₀ band edges and the G₀W₀ gap of both codes.

With the current CP2K master, Σˣ of a slab converges slowly with *N*, and on Γ-centred meshes (odd *N*) it alternates against even *N*. There are two causes, and the pull request removes both:

- Charges of the Γ-point model. The model of *V*(***q***) and *W*(***q***) near Γ was weighted with the exact charges of the densities of the real-space grid points. *V*(***q***) and *W*(***q***) themselves are built from the RI-fitted densities, whose charges differ from the exact ones by the RI fitting error. This mismatch is an error of order 1/*N* that does not cancel. With the pull request the model of a slab carries the charges of the fitted densities.
- *V* at the mesh point ***q*** = 0 of a Γ-centred mesh. It was rebuilt from ***K***(0) = ***M***(0)⁻¹***V***(0)^{1/2}; the square root of the Coulomb matrix drops all eigenvalues ≤ 0, and ***V***(0) of a slab without its ***G*** = 0 term has a negative eigenvalue. In addition, the value at ***q*** = 0 was replaced by an average over the neighbouring mesh points. The Coulomb interaction of a slab has a cusp at ***q*** = 0 (it depends on |***q***|), and the average misses it by order 1/*N*. With the pull request, *V*(***q*** = 0) of a slab is ***M***(0)⁻¹***V***(0)***M***(0)⁻¹ in full, which is the limit ***q*** → 0 from every direction; the average over the neighbours is no longer used for Σˣ, and the Γ-point model enters at ***q*** = 0 with its ***G*** ≠ 0 terms.

Each of the two changes was also tested alone; one alone is not enough.

Not changed by the pull request: 3D crystals (they keep the exact charges, because in a dense 3D crystal the fitted charges can be dominated by nearly linearly dependent RI functions), all-electron G₀W₀ with frozen core bands (it keeps its own treatment of ***q*** = 0), and the correlation self-energy Σᶜ apart from the charges of the model (*W*(***q*** = 0) still uses the average over the neighbours).

## Test set

- Four 2D systems: an H₂ monolayer, an H₂ bilayer, an hBN monolayer and a MoS₂ monolayer.
- How the set was chosen: the H₂ monolayer is the kind of system of the 2D regtests in `QS/regtest-gw-realspace-kp`; the H₂ bilayer, hBN and MoS₂ were added as a thicker slab, a polar insulator and a semiconductor with a transition metal.
- k meshes *N*×*N* with *N* = 3, 4, ..., 16 and 20, 21, 24, 25, 32, 33 (H₂ monolayer: 30, 31 instead of 32, 33). Odd *N* is a Γ-centred mesh, even *N* is not. The H₂ monolayer was also run on *N* = 17, 18, 19 with the current CP2K master.
- Meshes run with one code only: hBN on *N* = 3, 4 and the H₂ bilayer on *N* = 3 (pull request only), and the H₂ monolayer on *N* = 17, 18, 19 (current CP2K master only). `results.csv` contains them; the table of all test cases lists only the 77 meshes with both codes.
- In total 160 runs: 80 with the current CP2K master and 80 with the pull request. Every run that was started finished, and no result was removed.

## Code versions

- "Current CP2K master": the runs were made with the code of https://github.com/cp2k/cp2k/pull/7104 before it was merged. The current CP2K master contains this code. As a check, hBN and MoS₂ on 9×9 and 12×12 were repeated with the current CP2K master and give identical Hartree-Fock values.
- "Pull request": the changes of the pull request applied to that same code. The same check with the pull request on top of the current CP2K master again gives identical values.

All runs were made on Noctua 2 (PC2 Paderborn) with 2 MPI ranks and 1 thread per rank.

## Settings

G₀W₀@PBE with small settings, so that meshes up to 33×33 are cheap: SZV basis sets (SZV-GTH for H₂, SZV-MOLOPT-SR-GTH for hBN and MoS₂), GTH-PBE pseudopotentials, RI basis from `AUTO_RI` with `RI_AO_RATIO 3`, real-space grid with `RS_AO_RATIO 3`, 8 time and frequency points, `CUTOFF 250` (H₂) or `300` (hBN, MoS₂), `PERIODIC XY` with the analytic Poisson solver. The cell height is 8 Å (H₂ monolayer), 14 Å (H₂ bilayer) and 15 Å (hBN, MoS₂). The input of each system is `runs/<system>/template.inp` with `KMESH` as placeholder for *N*.

The quantity shown is the Hartree-Fock energy of the highest occupied band at Γ, *ε*_PBE + Σˣ − *v*_xc, in eV ("HF VBM at Γ"). It contains Σˣ and no Σᶜ, so it shows the convergence of Σˣ alone. It is read from the file `bandstructure_SCF_and_G0W0` of each run.

## Result

![](fig_slab_hf_vbm_vs_kmesh.png)

The figure shows the HF VBM at Γ against *N* for *N* ≥ 5, in meV relative to the value of the pull request on the largest mesh of each system (*E*_ref).

- With the pull request, odd and even meshes lie on one curve. From *N* = 12 on, every value of all four systems is within 3 meV of the value on the largest mesh, and from *N* = 20 on within 1 meV.
- With the current CP2K master, the values on the largest meshes (*N* = 24 to 33) are still 2–25 meV away from this limit, and odd and even *N* differ by 3–13 meV. Example, H₂ monolayer on *N* = 30 / 31: −16.372 / −16.382 eV with the current CP2K master, −16.366 / −16.365 eV with the pull request. hBN on *N* = 32 / 33: −11.204 / −11.194 eV against −11.213 / −11.213 eV.
- Both codes approach the same limit; the current CP2K master does so slowly, with an error of order 1/*N*. The H₂ monolayer on 15×15 is 46 meV from the limit with the current CP2K master and 1 meV with the pull request.
- The even meshes change as well, because the charges of the model enter on every mesh (H₂ monolayer on 16×16: 13 meV from the limit with the current CP2K master, 2 meV with the pull request).
- On small meshes (*N* ≤ 10) the pull request is not always closer to the limit than the current CP2K master. MoS₂ on 5×5: +93 meV with the pull request against −13 meV with the current CP2K master; on *N* = 6, 8, 10 it is 64, 22, 15 meV against 50, 12, 7 meV. H₂ bilayer on 5×5 and 7×7: +47 and +19 meV against −2 and −6 meV.

## Open point: Σᶜ

The G₀W₀ band gap of the slabs still differs between odd and even *N* with the pull request. For hBN, neighbouring meshes with 11 ≤ *N* ≤ 16 differ by 58–113 meV, and 32×32 and 33×33 by 48 meV; the current CP2K master gives nearly the same differences (62–117 meV and 46 meV). The Hartree-Fock energy of the highest occupied band at Γ no longer shows such a difference; the remaining one is attributed to Σᶜ, where *W*(***q*** = 0) still uses the average over the neighbours. The pull request does not address this. The G₀W₀ gaps of all runs are in the table of all test cases.

## Sixteen 2D materials with realistic settings

### Test set

- 16 monolayers: MoS₂, MoSe₂, MoTe₂, WS₂, WSe₂, WTe₂ (2H structure), SnS₂, SnSe₂, HfS₂, HfSe₂, ZrS₂, ZrSe₂, PtS₂, PtSe₂ (1T structure), hBN and SiC (planar honeycomb).
- How the set was chosen: common semiconducting monolayers of the transition-metal dichalcogenide families, plus two planar honeycomb monolayers. The set was fixed before the runs.
- k meshes *N*×*N* with every *N* from 6 to 18 (odd *N* is a Γ-centred mesh), with the current CP2K master and with the pull request: 16 × 2 × 13 = 416 runs. All 416 runs finished, and no result was removed.

### Settings and code versions

G₀W₀@PBE with aug-DZVP-MOLOPT-GTH-q*N*-tier-2 basis sets (file `BASIS_AUG_MOLOPT_GTH`), GTH-PBE pseudopotentials, `CUTOFF 500`, `REL_CUTOFF 100`, `PERIODIC XY` with the analytic Poisson solver, 30 time and frequency points, Padé analytic continuation, RI basis from `AUTO_RI` with `RI_AO_RATIO 3`, real-space grid with `RS_AO_RATIO 6`, Broyden mixing in the SCF. The structures are built with `ase.build` (`mx2`, `graphene`) from the lattice constants and layer thicknesses listed in `2d_materials/scripts/make_inputs.py`; the cell height is 20 Å.

The two codes are the current CP2K master and the pull request applied on it. Each run used 2 MPI ranks with 8 threads each; 14 materials ran on Otus, WSe₂ and MoS₂ on Noctua 2 (both PC2 Paderborn).

Five energies are read from the output `gw.out` of every run (`2d_materials/results_2d.txt`, in eV): the G₀W₀ valence band maximum (VBM), conduction band minimum (CBM) and indirect gap, and the Hartree-Fock VBM and CBM (*ε*_PBE + Σˣ − *v*_xc; they contain Σˣ and no Σᶜ).

In all figures the red dashed line with circles is the current CP2K master and the blue line with squares is the pull request. The y axis is the energy minus a rounded reference energy that is given in the axis label, in meV. "Converged value" below means the mean of *N* = 16 and 18 of the same code. The headline measure is the distance of the odd meshes from the curve through the even meshes, |*E*(*N*) − (*E*(*N*−1) + *E*(*N*+1))/2|, averaged over the odd meshes *N* = 9, 11, 13, 15, 17; "smaller" and "larger" mean by more than 2 meV. The distance of the odd meshes from the converged value is given as a second measure. The converged values of the two codes agree within 1 meV for all 16 materials and all five energies, and on every even mesh the two codes agree within 3 meV.

### Hartree-Fock VBM (Σˣ alone)

![](2d_materials/fig_2d_hf_vbm_vs_kmesh.png)

- With the current CP2K master, the value on an odd mesh lies below the curve through the even meshes. With the pull request the odd meshes are on or close to that curve: for hBN, the odd meshes *N* = 9, 11, 13 are 16, 9, 5 meV below the converged value with the current CP2K master and 6, 3, 2 meV above it with the pull request; for HfS₂, 24, 13, 8 meV below against 4, 1, 0 meV.
- Distance of the odd meshes from the curve through the even meshes: smaller with the pull request for 14 of 16 materials, the same within 2 meV for 2 of 16 (SnS₂, SnSe₂), larger for 0 of 16. Distance from the converged value: smaller for 9 of 16, the same for 7 of 16, larger for 0 of 16.
- For the Hf and Zr dichalcogenides the Hartree-Fock VBM still alternates between odd and even *N* with the pull request, less than before (distance from the even-mesh curve: HfS₂ 22 → 13 meV, ZrS₂ 27 → 17 meV, HfSe₂ 44 → 34 meV, ZrSe₂ 65 → 54 meV). SnS₂ and SnSe₂ scatter by about 10 meV with both codes and do not improve.
- On 7×7 the pull request is further from the converged value for the six 2H monolayers, hBN and SiC (MoS₂: 104 against 70 meV); there its value is close to the curve through the even meshes, which is itself far from converged (127 meV on 6×6, 36 meV on 8×8).

The corresponding figure for the Hartree-Fock CBM is `2d_materials/fig_2d_hf_cbm_vs_kmesh.png`: distance of the odd meshes from the even-mesh curve smaller for 10 of 16 materials, the same for 6 of 16, larger for 0 of 16; distance from the converged value smaller for 7 of 16, the same for 6 of 16, larger for 3 of 16 (PtS₂, PtSe₂, SiC).

### G₀W₀ VBM

![](2d_materials/fig_2d_vbm_vs_kmesh.png)

- Distance of the odd meshes from the curve through the even meshes: smaller with the pull request for 13 of 16 materials, the same within 2 meV for 2 of 16 (SnS₂, SnSe₂), larger for 1 of 16 (PtSe₂, 3 → 5 meV). HfS₂ on *N* = 9 and 11 lies 18 and 11 meV below the mean of the two neighbouring even meshes with the current CP2K master, and 5 and 2 meV with the pull request.
- An offset of the odd meshes remains, because on a Γ-centred mesh the value of *W*(***q*** = 0) in Σᶜ is still the average over the neighbouring mesh points (the fitted charges of the model enter *W* as well, the value at ***q*** = 0 does not change otherwise): for hBN the odd meshes *N* = 9 to 17 lie 35 to 9 meV below the neighbouring even meshes with the current CP2K master and 18 to 6 meV with the pull request.
- Distance from the converged value over the odd meshes *N* = 9 to 17: smaller with the pull request for 4 of 16 materials (PtS₂, SiC, SnS₂, hBN), the same within 2 meV for 6 of 16, larger for 6 of 16 (HfSe₂, ZrSe₂, PtSe₂, MoTe₂, WSe₂, WTe₂). The larger distances are 2 to 4 meV larger: on the even meshes the VBM of these materials approaches the converged value from above, and the values of the current CP2K master on odd meshes, which are too low against the even meshes, are for that reason nearer to the converged value (WSe₂ on *N* = 11: +2 meV against +11 meV; even meshes *N* = 10 and 12: +7 and +5 meV).

### G₀W₀ CBM

![](2d_materials/fig_2d_cbm_vs_kmesh.png)

- Distance of the odd meshes from the curve through the even meshes: smaller with the pull request for 5 of 16 materials (HfS₂, ZrS₂, SnS₂, SnSe₂, SiC), the same within 2 meV for 9 of 16, larger for 2 of 16 (PtS₂ 6 → 10 meV, PtSe₂ 7 → 11 meV).
- For the six 2H monolayers the CBM of the two codes agrees within 3 meV on every mesh.
- For SnS₂, SnSe₂, HfS₂ and ZrS₂ the odd meshes lie 2 to 10 meV above the neighbouring even meshes with the current CP2K master (*N* = 9 to 17) and within 3 meV of them with the pull request.
- hBN: the CBM on odd meshes is 15 to 30 meV above the neighbouring even meshes with both codes (*N* = 9 to 17); this is the offset from *W*(***q*** = 0) in Σᶜ. PtS₂ and PtSe₂ on *N* = 13 and 17 are 12 to 18 meV below the converged value with both codes.
- Distance from the converged value over the odd meshes *N* = 9 to 17: smaller with the pull request for 2 of 16 materials, the same within 2 meV for 10 of 16, larger for 4 of 16 (HfSe₂, PtS₂, PtSe₂, ZrSe₂).

### G₀W₀ gap

![](2d_materials/fig_2d_gap_vs_kmesh.png)

- Distance of the odd meshes from the curve through the even meshes: smaller with the pull request for 14 of 16 materials, the same within 2 meV for 1 of 16 (SnSe₂), larger for 1 of 16 (PtSe₂, 7 → 16 meV).
- With the current CP2K master, the gap on an odd mesh lies above the curve through the even meshes. With the pull request it lies on that curve or a few meV below it for the Mo, W, Hf and Zr monolayers: HfS₂ on *N* = 9, 11, 13 is 30, 18, 12 meV above the mean of the two neighbouring even meshes with the current CP2K master and 4 meV with the pull request; MoS₂ is 20, 3, 3 meV above with the current CP2K master, and 4 meV above, 5 and 3 meV below with the pull request.
- Distance from the converged value over the odd meshes *N* = 9 to 17: smaller with the pull request for 4 of 16 materials (PtS₂, SiC, SnS₂, hBN), the same within 2 meV for 2 of 16 (HfS₂, SnSe₂), larger for 10 of 16 (the six 2H monolayers, HfSe₂, ZrS₂, ZrSe₂, PtSe₂). The gap on the even meshes rises with *N* towards the converged value, so the odd-mesh values of the current CP2K master, which are too high against the even meshes, are nearer to the converged value: the error of Σˣ on odd meshes partly cancelled the slow convergence with *N*. Example, ZrSe₂ on *N* = 9 and 11: 24 and 4 meV below the converged value with the current CP2K master, 47 and 18 meV with the pull request; the even meshes *N* = 8, 10, 12 are 55, 28, 12 meV below.
- On 7×7 the gap with the pull request is 23 to 53 meV lower than with the current CP2K master for all 16 materials and, except for hBN, further from the converged value.
- hBN and SiC keep an offset between odd and even meshes with the pull request: hBN 43 meV on *N* = 9 and 22 meV on *N* = 17 (current CP2K master: 65 and 25 meV), SiC 29 and 6 meV (48 and 10 meV). It comes from Σᶜ: the fitted charges of the model enter *W* as well, but on a Γ-centred mesh the value of *W*(***q*** = 0) is still the average over the nearest mesh points around Γ, and in 2D *W*(***q***) changes near Γ on a length in ***q*** that is shorter than the spacing of these meshes. Two alternatives for *W*(***q*** = 0), the exact value and a linear extrapolation in |***q***| from the two nearest rings of mesh points, were tested for hBN and were not better; they are not part of the pull request.

The counts and the mean distances of every material are in `2d_materials/odd_mesh_deviation_counts.txt`.

## Files

- `runs/<system>/template.inp`: input of the system with `KMESH` as placeholder (`H2_monolayer`, `H2_bilayer`, `hBN_monolayer`, `MoS2_monolayer`).
- `runs/<system>/current_cp2k_master/k<N>/` and `runs/<system>/pull_request/k<N>/`: input `run.inp`, output `run.out` and band structure file `bandstructure_SCF_and_G0W0` of every run.
- `results.csv`: system, code, *N*, HF VBM at Γ in eV and G₀W₀ gap in eV (the indirect gap printed in the output) of all 160 runs.
- `table_of_all_test_cases.md`: the same values for the 77 meshes that were run with both codes.
- `fig_slab_hf_vbm_vs_kmesh.png` (and `.pdf`): the figure above.
- `scripts/`: `run_series.sh` runs one series of meshes, `hfk2.sh` reads the Hartree-Fock band edges from the band structure files, `collect.sh` writes `results.csv`, `plot_slab_hf_vbm.py` draws the figure and `table_of_all_test_cases.py` writes the table.
- `2d_materials/results_2d.txt`: material, code (`m2` = current CP2K master, `f2` = pull request), *N*, G₀W₀ VBM, CBM and gap, Hartree-Fock VBM and CBM in eV of all 416 runs of the sixteen 2D materials.
- `2d_materials/odd_mesh_deviation_counts.txt`: for every material and both codes, the mean distance of the odd meshes *N* = 9 to 17 from the converged value and from the curve through the even meshes, and the counts.
- `2d_materials/fig_2d_hf_vbm_vs_kmesh.png`, `fig_2d_hf_cbm_vs_kmesh.png`, `fig_2d_vbm_vs_kmesh.png`, `fig_2d_cbm_vs_kmesh.png`, `fig_2d_gap_vs_kmesh.png` (and `.pdf`): the figures of the sixteen 2D materials.
- `2d_materials/runs/<material>.tar.gz`: `<material>/template.inp` (input with `KMESH` as placeholder) and, for both codes and every *N*, the output `gw.out` and the band structure file `bandstructure_SCF_and_G0W0` (`<material>/m2/k<N>/`, `<material>/f2/k<N>/`).
- `2d_materials/scripts/`: `make_inputs.py` with `header.inp` writes the inputs, `run_login.sh`, `run_login_otus.sh` and `job.sh` run one series of meshes, `collect_2d.sh` writes `results_2d.txt` and `plot_2d.py` draws the figures.
