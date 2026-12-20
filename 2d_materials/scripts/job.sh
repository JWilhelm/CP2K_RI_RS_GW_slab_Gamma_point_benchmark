#!/bin/bash
# G0W0@PBE band edges of two 2D materials on N x N x 1 meshes, current CP2K master (m2) and this pull request (f2):
# one node per (material, code), meshes run one after the other.
#SBATCH -N 4
#SBATCH -t 08:00:00
#SBATCH -p normal
#SBATCH -A hpc-prf-dyncrys
#SBATCH -J 2d_gamma
#SBATCH -o job_%j.out
C=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0093_slab_gamma_odd_mesh
R=$C/realistic_2d
module --force purge; module load DefaultModules toolchain foss/2025b
export CP2K_DATA_DIR=$C/source_m2/data OMP_NUM_THREADS=16 OMP_STACKSIZE=256M OPENBLAS_NUM_THREADS=1
series() {  # material code
  for N in $MESHES; do
    D=$R/$1/$2/k$N; mkdir -p $D; cd $D
    sed "s/KMESH/$N/g" $R/$1/template.inp > gw.inp
    LD_LIBRARY_PATH=$C/runtime_$2:$LD_LIBRARY_PATH srun --exact -N 1 -n 8 -c 16 --cpu-bind=cores \
      $C/runtime_$2/cp2k.psmp -i gw.inp -o gw.out > run.log 2>&1
    echo "$(date +%H:%M) $1 $2 k$N $(grep -E '^ CP2K  ' gw.out | awk '{print $NF}')"
    rm -f *.wfn* *RESTART* *.kp 2>/dev/null
  done
}
for m in $MATERIALS; do for c in m2 f2; do series $m $c & done; done
wait
