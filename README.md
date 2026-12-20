# Γ-point correction of periodic RI-RS G₀W₀ in CP2K for 2D slabs: convergence with the k mesh

This repository contains all inputs, outputs and scripts of the benchmark for a CP2K pull request that changes the Γ-point (*q* → 0) correction of periodic RI-RS G₀W₀ with k-points (`&PROPERTIES &BANDSTRUCTURE &GW` with `&RI_RS`) for 2D slabs (`PERIODIC XY`). The pull request builds on https://github.com/cp2k/cp2k/pull/7104, which introduced a periodic Gaussian model for this correction. The benchmark tests how the exchange self-energy Σˣ of four slabs depends on the k mesh *N*×*N*×1, with the current CP2K master and with the pull request.

With the current CP2K master, Σˣ of a slab converges slowly with *N*, and on Γ-centred meshes (odd *N*) it alternates against even *N*. There are two causes, and the pull request removes both:

- Charges of the Γ-point model. The model of *V*(***q***) and *W*(***q***) near Γ was weighted with the exact charges of the densities of the real-space grid points. *V*(***q***) and *W*(***q***) themselves are built from the RI-fitted densities, whose charges differ from the exact ones by the RI fitting error. This mismatch is an error of order 1/*N* that does not cancel. With the pull request the model of a slab carries the charges of the fitted densities.
- *V* at the mesh point ***q*** = 0 of a Γ-centred mesh. It was rebuilt from ***K***(0) = ***M***(0)⁻¹***V***(0)^{1/2}; the square root of the Coulomb matrix drops all eigenvalues ≤ 0, and ***V***(0) of a slab without its ***G*** = 0 term has a negative eigenvalue. In addition, the value at ***q*** = 0 was replaced by an average over the neighbouring mesh points. The Coulomb interaction of a slab has a cusp at ***q*** = 0 (it depends on |***q***|), and the average misses it by order 1/*N*. With the pull request, *V*(***q*** = 0) of a slab is ***M***(0)⁻¹***V***(0)***M***(0)⁻¹ in full, which is the limit ***q*** → 0 from every direction; the average over the neighbours is no longer used for Σˣ, and the Γ-point model enters at ***q*** = 0 with its ***G*** ≠ 0 terms.

Each of the two changes was also tested alone; one alone is not enough.

Not changed by the pull request: 3D crystals (they keep the exact charges, because in a dense 3D crystal the fitted charges can be dominated by nearly linearly dependent RI functions), all-electron G₀W₀ with frozen core bands (it keeps its own treatment of ***q*** = 0), and the correlation self-energy Σᶜ apart from the charges of the model (*W*(***q*** = 0) still uses the average over the neighbours).

## Test set

- Four 2D systems: an H₂ monolayer, an H₂ bilayer, an hBN monolayer and a MoS₂ monolayer.
- How the set was chosen: the H₂ monolayer is the kind of system of the 2D regtests in `QS/regtest-gw-realspace-kp`; the H₂ bilayer, hBN and MoS₂ were added as a thicker slab, a polar insulator and a semiconductor with a transition metal.
- k meshes *N*×*N*×1 with *N* = 3, 4, ..., 16 and 20, 21, 24, 25, 32, 33 (H₂ monolayer: 30, 31 instead of 32, 33). Odd *N* is a Γ-centred mesh, even *N* is not. The H₂ monolayer was also run on *N* = 17, 18, 19 with the current CP2K master.
- Meshes run with one code only: hBN on *N* = 3, 4 and the H₂ bilayer on *N* = 3 (pull request only), and the H₂ monolayer on *N* = 17, 18, 19 (current CP2K master only). `results.csv` contains them; the table of all test cases lists only the 77 meshes with both codes.
- In total 160 runs: 80 with the current CP2K master and 80 with the pull request. Every run that was started finished, and no result was removed.

## Code versions

- "Current CP2K master": the runs were made with the code of https://github.com/cp2k/cp2k/pull/7104 before it was merged. The current CP2K master contains this code. As a check, hBN and MoS₂ on 9×9×1 and 12×12×1 were repeated with the current CP2K master and give identical Hartree-Fock values.
- "Pull request": the changes of the pull request applied to that same code. The same check with the pull request on top of the current CP2K master again gives identical values.

All runs were made on Noctua 2 (PC2 Paderborn) with 2 MPI ranks and 1 thread per rank.

## Settings

G₀W₀@PBE with small settings, so that meshes up to 33×33×1 are cheap: SZV basis sets (SZV-GTH for H₂, SZV-MOLOPT-SR-GTH for hBN and MoS₂), GTH-PBE pseudopotentials, RI basis from `AUTO_RI` with `RI_AO_RATIO 3`, real-space grid with `RS_AO_RATIO 3`, 8 time and frequency points, `CUTOFF 250` (H₂) or `300` (hBN, MoS₂), `PERIODIC XY` with the analytic Poisson solver. The cell height is 8 Å (H₂ monolayer), 14 Å (H₂ bilayer) and 15 Å (hBN, MoS₂). The input of each system is `runs/<system>/template.inp` with `KMESH` as placeholder for *N*.

The quantity shown is the Hartree-Fock energy of the highest occupied band at Γ, *ε*_PBE + Σˣ − *v*_xc, in eV ("HF VBM at Γ"). It contains Σˣ and no Σᶜ, so it shows the convergence of Σˣ alone. It is read from the file `bandstructure_SCF_and_G0W0` of each run.

## Result

![](fig_slab_hf_vbm_vs_kmesh.png)

The figure shows the HF VBM at Γ against *N* for *N* ≥ 5, in meV relative to the value of the pull request on the largest mesh of each system (*E*_ref).

- With the pull request, odd and even meshes lie on one curve. From *N* = 12 on, every value of all four systems is within 3 meV of the value on the largest mesh, and from *N* = 20 on within 1 meV.
- With the current CP2K master, the values on the largest meshes (*N* = 24 to 33) are still 2–25 meV away from this limit, and odd and even *N* differ by 3–13 meV. Example, H₂ monolayer on *N* = 30 / 31: −16.372 / −16.382 eV with the current CP2K master, −16.366 / −16.365 eV with the pull request. hBN on *N* = 32 / 33: −11.204 / −11.194 eV against −11.213 / −11.213 eV.
- Both codes approach the same limit; the current CP2K master does so slowly, with an error of order 1/*N*. The H₂ monolayer on 15×15×1 is 46 meV from the limit with the current CP2K master and 1 meV with the pull request.
- The even meshes change as well, because the charges of the model enter on every mesh (H₂ monolayer on 16×16×1: 13 meV from the limit with the current CP2K master, 2 meV with the pull request).
- On small meshes (*N* ≤ 10) the pull request is not always closer to the limit than the current CP2K master. MoS₂ on 5×5×1: +93 meV with the pull request against −13 meV with the current CP2K master; on *N* = 6, 8, 10 it is 64, 22, 15 meV against 50, 12, 7 meV. H₂ bilayer on 5×5×1 and 7×7×1: +47 and +19 meV against −2 and −6 meV.

## Open point: Σᶜ

The G₀W₀ band gap of the slabs still differs between odd and even *N* with the pull request. For hBN, neighbouring meshes with 11 ≤ *N* ≤ 16 differ by 58–113 meV, and 32×32×1 and 33×33×1 by 48 meV; the current CP2K master gives nearly the same differences (62–117 meV and 46 meV). The Hartree-Fock energy of the highest occupied band at Γ no longer shows such a difference; the remaining one is attributed to Σᶜ, where *W*(***q*** = 0) still uses the average over the neighbours. The pull request does not address this. The G₀W₀ gaps of all runs are in the table of all test cases.

## Files

- `runs/<system>/template.inp`: input of the system with `KMESH` as placeholder (`H2_monolayer`, `H2_bilayer`, `hBN_monolayer`, `MoS2_monolayer`).
- `runs/<system>/current_cp2k_master/k<N>/` and `runs/<system>/pull_request/k<N>/`: input `run.inp`, output `run.out` and band structure file `bandstructure_SCF_and_G0W0` of every run.
- `results.csv`: system, code, *N*, HF VBM at Γ in eV and G₀W₀ gap in eV (the indirect gap printed in the output) of all 160 runs.
- `table_of_all_test_cases.md`: the same values for the 77 meshes that were run with both codes.
- `fig_slab_hf_vbm_vs_kmesh.png` (and `.pdf`): the figure above.
- `scripts/`: `run_series.sh` runs one series of meshes, `hfk2.sh` reads the Hartree-Fock band edges from the band structure files, `collect.sh` writes `results.csv`, `plot_slab_hf_vbm.py` draws the figure and `table_of_all_test_cases.py` writes the table.
