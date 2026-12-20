#!/bin/bash
# labels of the series folders: pr = current CP2K master (code of cp2k/cp2k#7104), fix = this pull request
# HF energy (eps_DFT + Sigma_x - v_xc) of the highest occupied band at Gamma (first band-path point)
# and G0W0 band edges of every run of the four slab series; writes results.csv
C=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0093_slab_gamma_odd_mesh
rm -f $C/results.csv
for s in h2 h2bi hbn mos2; do for l in master pr fix; do for d in $C/$s/$l/k*; do
  [ -f $d/bandstructure_SCF_and_G0W0 ] || continue
  N=${d##*/k}
  hf=$(awk '/kpoint:/{n++} n==1 && $2=="(occ)"{e=$4+$6-$7; if(h==""||e>h)h=e} END{printf "%.4f", h}' $d/bandstructure_SCF_and_G0W0)
  out=$(ls $d/*.out | head -1)
  gap=$(grep "G0W0 indirect band gap" $out | tail -1 | awk '{print $NF}')
  echo "$s,$l,$N,$hf,$gap" >> $C/results.csv
done; done; done
sort -t, -k1,1 -k2,2 -k3,3n -o $C/results.csv $C/results.csv
sed -i "1i system,code,N,HF_VBM_Gamma_eV,G0W0_gap_eV" $C/results.csv
