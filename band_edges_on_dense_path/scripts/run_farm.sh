#!/bin/bash
#SBATCH -J v7farm
#SBATCH -p normal
#SBATCH -A hpc-prf-dyncrys
#SBATCH --qos=nhr_high_normal
#SBATCH -N 1
#SBATCH --ntasks=24
#SBATCH --cpus-per-task=8
#SBATCH --mem=700G
#SBATCH -t 04:00:00
#SBATCH -o v7farm_%j.out
# G0W0@PBE band edges on the dense path, current CP2K master after #7185 (m7) and this pull request on top (p7).
# Usage: sbatch v7farm.sh <list file with lines: material code N>
C=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0093_slab_gamma_odd_mesh
V=$C/v2
source /etc/profile >/dev/null 2>&1 || true; module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
export CP2K_DATA_DIR=$C/src_v7_master/data OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=8 OMP_STACKSIZE=256M
run() {
  M=$1; CODE=$2; N=$3; RT=$([ $CODE = m7 ] && echo v7master || echo v7pr)
  D=$V/$M/$CODE/k$N; grep -qs "PROGRAM ENDED" $D/gw.out && return; mkdir -p $D; cd $D
  sed "s/KMESH/$N/g" $V/$M/template.inp > gw.inp
  LD_LIBRARY_PATH=$C/runtime_$RT:$LD_LIBRARY_PATH srun --exact --mem=55G -n 2 -c 8 --cpu-bind=cores $C/runtime_$RT/cp2k.psmp -i gw.inp -o gw.out > run.log 2>&1
  echo "$(date +%H:%M) $M $CODE k$N $(grep -E '^ CP2K  ' gw.out | awk '{print $NF}')" >> $V/progress_v7.txt
  rm -f *.wfn* *.kp *RESTART* 2>/dev/null
}
export -f run; export C V
xargs -P 12 -L 1 bash -c 'run $0 $1 $2' < $1
