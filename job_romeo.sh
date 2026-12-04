#!/bin/bash
#SBATCH --job-name=lulesh_rmdraux
#SBATCH --account=r260105
#SBATCH --mem=4G
#SBATCH --constraint=x64cpu
#SBATCH --ntasks=8
#SBATCH --time=00:15:00
#SBATCH --output=/scratch_p/%u/slurm-%j.out
#SBATCH --error=/scratch_p/%u/slurm-%j.err

romeo_load_x64cpu_env
spack load apptainer
export APPTAINER_CACHEDIR=/scratch_p/$USER/.apptainer_cache
mkdir -p /scratch_p/$USER/output

echo "JobID $SLURM_JOB_ID - $USER - $SLURM_JOB_NODELIST - $(date)"

srun --mpi=pmix_v3 apptainer exec \
    --bind /scratch_p/$USER/output:/data \
    /scratch_p/$USER/lulesh-$USER.sif \
    /app/bin/lulesh2.0 -s 20 -i 100
