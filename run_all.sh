#!/bin/bash
# Run the inputs of one folder with one build; outputs: results_<name>/<folder>_<ranks>_ranks/<case>/. A case with an output is not run again.
# Usage: run_all.sh <cp2k.psmp> <CP2K data directory> <name> <folder: prepare, long, short or control> <MPI ranks> <parallel runs> [filter]
# First "prepare" with the current CP2K master, then link_prepared.sh, then the others.
set -u
export CP2K_BINARY=$1 CP2K_DATA_DIR=$2 RESULTS=$PWD/results_$3/$4_$5_ranks INPUTS=$PWD/runs_$4 RANKS=$5
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
one_run() {
  [ -e "$RESULTS/$1/exit_code" ] && exit 0
  mkdir -p "$RESULTS/$1"; cp "$INPUTS/$1/run.inp" "$RESULTS/$1"; cd "$RESULTS/$1" || exit 1
  nice -n 10 timeout 3600 mpirun --bind-to none -n "$RANKS" "$CP2K_BINARY" -i run.inp -o run.out > run.stdout 2>&1
  echo $? > exit_code
  rm -f run.inp
}
export -f one_run
ls "$INPUTS" | grep -E -- "${7:-.}" | xargs -P "$6" -I{} bash -c 'one_run {}'
