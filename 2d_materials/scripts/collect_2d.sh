#!/bin/bash
# Band edges of all finished 2D runs: material code N, G0W0 VBM CBM gap, HF VBM CBM (eV), into results_2d.txt
R=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0093_slab_gamma_odd_mesh/realistic_2d
cd $R
{
echo "# material code N (N x N x 1)  G0W0@PBE VBM CBM gap  HF@PBE VBM CBM (eV); code m2 = current CP2K master, f2 = this pull request"
for f in */*/k*/gw.out; do
  IFS=/ read m c k x <<< "$f"
  grep -q "G0W0 indirect band gap" $f || continue
  printf "%-7s %s %3s" $m $c ${k#k}
  for s in "G0W0 valence band maximum" "G0W0 conduction band minimum" "G0W0 indirect band gap" \
           "Hartree-Fock with SCF orbitals valence band maximum" "Hartree-Fock with SCF orbitals conduction band minimum"; do
    grep "$s" $f | tail -1 | awk '{printf " %9.4f", $NF}'
  done
  echo
done | sort -k1,1 -k2,2 -k3,3n
} > results_2d.txt
