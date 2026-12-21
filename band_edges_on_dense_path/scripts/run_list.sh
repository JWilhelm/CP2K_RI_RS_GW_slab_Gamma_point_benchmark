#!/bin/bash
# list 3 of the v2 farm on the Otus login node (node load below 10 %): 4 runs at a time, 2 MPI ranks x 8 threads each
C=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0093_slab_gamma_odd_mesh
V=$C/v2
source /etc/profile >/dev/null 2>&1 || true; module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
export CP2K_DATA_DIR=$C/src_v7_master/data OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=8 OMP_STACKSIZE=256M
run() {
  M=$1; CODE=$2; N=$3; RT=$([ $CODE = m7 ] && echo v7master || echo v7pr)
  D=$V/$M/$CODE/k$N; mkdir -p $D; cd $D
  sed "s/KMESH/$N/g" $V/$M/template.inp > gw.inp
  LD_LIBRARY_PATH=$C/runtime_$RT:$LD_LIBRARY_PATH nice -n 10 mpirun --bind-to none -n 2 $C/runtime_$RT/cp2k.psmp -i gw.inp -o gw.out > run.log 2>&1 < /dev/null
  echo "$(date +%H:%M) $M $CODE k$N $(grep -E '^ CP2K  ' gw.out | awk '{print $NF}') login" >> $V/progress_v7.txt
  rm -f *.wfn* *.kp *RESTART* 2>/dev/null
}
export -f run; export C V
xargs -P 4 -L 1 bash -c 'run $0 $1 $2' < $1
