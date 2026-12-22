# CP2K: core-shell MD without SHELL_OPT starts at 0 K

CP2K generates the start velocities of the atoms from `TEMPERATURE`. With the core-shell model, core and shell are moved, and they got these velocities only if the input contains the section `MOTION/SHELL_OPT`. Without it the atoms are at rest after the first step, although the output reports the requested temperature. The pull request copies the velocities in every run. It also corrects `INITIALIZATION_METHOD VIBRATIONAL`, which crashed with the core-shell model.

## Test set and criteria

`cases.py` holds the test set and the criteria, written before the first run: UO2 with the core-shell model, 96 atoms, 300 K, two sets of mass fractions from the CP2K tests, all combinations of eight kinds of dynamics (NVE, NVE with fixed atoms, NPE_I, NPE_F, NVT, NVT with a thermostat for the relative motion, NPT_I, NPT_F) and five starts, plus the start from vibrational modes in NVE. 1 ps with 1 MPI rank, 20 steps with 1, 2 and 4 ranks.

Changed after the first short runs, nothing was removed:
- NPE_I and NPE_F were added, because these runs showed that a thermostat sets the velocities of core and shell from the atom in the first step, so that only ensembles without a thermostat are affected.
- The comparison of the two builds also covers runs that stop: identical means the same exit code, energies and final positions.

## Result

| | current CP2K master | pull request |
|---|---|---|
| generated velocities, no thermostat, 1 ps | right in 0 of 18 | right in 18 of 18 |
| generated velocities, thermostat, 1 ps | right in 16 of 16 | right in 16 of 16 |
| generated velocities, 20 steps, 1, 2 and 4 ranks | right in 48 of 102 | right in 102 of 102 |
| controls (`SHELL_OPT`, `VELOCITY`, full restart), 1 ps | right in 46 of 48 | right in 46 of 48, all 48 identical |
| controls, 20 steps | right in 138 of 144 | right in 138 of 144, all 144 identical |
| without the core-shell model | | identical in 3 of 3 |

With a thermostat, all energies and final positions are identical in both builds, except the conserved quantity printed for step 0: with the current CP2K master it lacks the kinetic energy and jumps in the first step.

The 18 cases without a thermostat contain the two starts from vibrational modes, which crash with the current CP2K master.

The controls that are not right are the same in both builds: NVE with fixed atoms, started from a full restart of a run without fixed atoms (both mass fractions). They heat up and stop with "Geometry check failed due to close atomic contacts". This pull request does not change them.

All runs: [table_all_cases.md](table_all_cases.md).

## Builds

`current_master`: the current CP2K master of 23 December 2026. `pull_request`: the same with `change_of_the_source.diff`; it was compiled before the change was committed, so both print the same source revision.

## Files

- `make_inputs.py`, `systems.py`, `cases_other_systems.py`, `uo2_displ.xyz` (from the CP2K regtests): inputs `runs_long/`, `runs_short/`, `runs_control/`, `runs_prepare/`
- `run_all.sh`, `link_prepared.sh`: run the inputs with one build; `prepared/`: restart files and vibrational modes
- `make_table.py`: evaluation, writes [table_all_cases.md](table_all_cases.md)
- `reduce_long_runs.py`: the energies of the 1 ps runs were reduced to every 10th step after the evaluation; the verdicts are the same with all steps
- `neutral_paths.py`: replaces user and project names in the outputs
