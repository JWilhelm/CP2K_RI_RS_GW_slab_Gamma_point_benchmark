#!/bin/bash
# usage: bash run_login_otus.sh <material> <code m2|f2|w0> <meshes...>  (m2 = runtime_master, f2 = runtime_pr, w0 = runtime_w0)
# G0W0@PBE band edges on N x N x 1 meshes on the login node: 2 MPI ranks x 8 OpenMP threads, meshes one after the other.
C=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0093_slab_gamma_odd_mesh
R=$C/realistic_2d
source /etc/profile >/dev/null 2>&1 || true; module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
M=$1; CODE=$2; RT=$(case $2 in m2) echo master;; f2) echo pr;; *) echo $2;; esac); shift 2
export CP2K_DATA_DIR=$C/source_pr/data LD_LIBRARY_PATH=$C/runtime_$RT:$LD_LIBRARY_PATH OMP_NUM_THREADS=8 \
       OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
for N in "$@"; do
  D=$R/$M/$CODE/k$N; mkdir -p $D; cd $D
  sed "s/KMESH/$N/g" $R/$M/template.inp > gw.inp
  nice -n 10 mpirun --bind-to none -n 2 $C/runtime_$RT/cp2k.psmp -i gw.inp -o gw.out > run.log 2>&1 < /dev/null
  echo "$(date +%H:%M) $M $CODE k$N $(grep -E '^ CP2K  ' gw.out | awk '{print $NF}')"
  rm -f *.wfn* *.kp *RESTART* 2>/dev/null
done
