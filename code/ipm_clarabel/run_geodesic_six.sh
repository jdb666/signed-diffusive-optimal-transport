#!/bin/bash
# The six problems of the paper's Table tab:newton (M=63, N=64), one process each.
# Usage: bash run_geodesic_six.sh [extra options of run_geodesic_clarabel.py]
# Timed runs are pinned to one P-core (logical CPU 0 of the i9-13950HX; P-cores are CPUs 0-15,
# E-cores 16-31) with one thread.  Override the pinning with CPUS=..., e.g. CPUS=16-23 for
# untimed runs on E-cores, or CPUS=0-7 with --method faer --threads 8.
cd "$(dirname "$0")"
export PYTHONPATH=/home/benamou/.cache/pylib-clarabel
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1} MKL_NUM_THREADS=${MKL_NUM_THREADS:-1}
CPUS=${CPUS:-0}
for metric in diffusive w2; do
  for case in peaked creneau diffuse; do
    taskset -c "$CPUS" python3 run_geodesic_clarabel.py --metric $metric --case $case --M 63 --N 64 "$@" 2>&1 | grep -v -e Axes3D -e warnings.warn
  done
done
