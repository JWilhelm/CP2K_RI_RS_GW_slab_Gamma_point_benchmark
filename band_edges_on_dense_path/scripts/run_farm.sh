#!/bin/bash
#SBATCH -A hpc-prf-metdyn
#SBATCH -p largemem
#SBATCH --qos=nhr_high_largemem
#SBATCH -N 1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=8
#SBATCH -t 04:00:00
#SBATCH -o v2farm_%j.out
# G0W0@PBE band edges on N x N x 1 (2D) and N x N x N (3D) Monkhorst-Pack meshes, dense band-structure path;
# m2 = current CP2K master (runtime_master), f2 = this pull request (runtime_pr4). Usage: sbatch v2farm.sh <list file>
C=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0093_slab_gamma_odd_mesh
V=$C/v2
source /etc/profile >/dev/null 2>&1 || true; module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
export CP2K_DATA_DIR=$C/source_pr/data OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=8 OMP_STACKSIZE=256M
run() {
  M=$1; CODE=$2; N=$3; RT=$([ $CODE = m2 ] && echo master || echo pr4)
  D=$V/$M/$CODE/k$N; mkdir -p $D; cd $D
  sed "s/KMESH/$N/g" $V/$M/template.inp > gw.inp
  LD_LIBRARY_PATH=$C/runtime_$RT:$LD_LIBRARY_PATH srun --exact -n 2 -c 8 --cpu-bind=cores $C/runtime_$RT/cp2k.psmp -i gw.inp -o gw.out > run.log 2>&1
  echo "$(date +%H:%M) $M $CODE k$N $(grep -E '^ CP2K  ' gw.out | awk '{print $NF}')" >> $V/progress.txt
  rm -f *.wfn* *.kp *RESTART* 2>/dev/null
}
export -f run; export C V
xargs -P 8 -L 1 bash -c 'run $0 $1 $2' < $1
