#!/bin/bash
# Collect the restart files and vibrational modes of the prepare runs in prepared/
for f in fractions_0.1_0.2 fractions_0.01_0.1; do
  mkdir -p prepared/$f
  cp results_current_master/prepare_1_ranks/restart__$f/run-1.restart results_current_master/prepare_1_ranks/modes__$f/run-VIBRATIONS-1.eig prepared/$f/
done
