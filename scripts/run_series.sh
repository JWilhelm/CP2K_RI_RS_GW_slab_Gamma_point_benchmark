#!/bin/bash
# usage: bash run_series.sh <series dir> <template> <label> <runtime> <meshes...>
# environment variables CP2K_EXP_* of the caller select the variant of the experimental build
C=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0093_slab_gamma_odd_mesh
module --force purge; module load DefaultModules; module load toolchain; module load foss/2025b
B=$1; T=$2; L=$3; RT=$4; shift 4
export CP2K_DATA_DIR=$C/source/data LD_LIBRARY_PATH=$C/$RT:$LD_LIBRARY_PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
for N in "$@"; do
  D=$B/$L/k$N; mkdir -p $D; cd $D
  sed "s/KMESH/$N/g" $B/$T > run.inp
  nice -n 10 mpirun --bind-to none -n 2 $C/$RT/cp2k.psmp -i run.inp -o run.out > run.log 2>&1 < /dev/null
  printf "%-10s k%-3s" $L $N
  for s in "Hartree-Fock with SCF orbitals valence" "Hartree-Fock with SCF orbitals conduction" "G0W0 valence" "G0W0 conduction"; do grep "$s" run.out 2>/dev/null | awk '{printf "%9s", $NF}'; done; echo
  rm -f *.wfn* *.kp *RESTART* 2>/dev/null
done
