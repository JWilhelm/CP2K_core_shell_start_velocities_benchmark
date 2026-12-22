#!/usr/bin/env python3
"""Write the inputs of cases.py: runs_long/, runs_short/ (UO2), runs_control/ (no core-shell model) and runs_prepare/, which make the restart
files and vibrational modes that the starts "restart", "restart_positions_only" and "vibrational" read (made once, used by both builds)."""
import pathlib
import random
import cases as c
import systems as b

KB, AMU = 3.166811563E-6, 1822.888486  # hartree per K, electron masses
MASS = {"U": 238.02891, "O": 15.9994}
SHELL_OPT = """  &SHELL_OPT
    MAX_ITER 200
    OPTIMIZER CG
    &CG
      &LINE_SEARCH
        TYPE 2PNT
      &END LINE_SEARCH
    &END CG
  &END SHELL_OPT
"""


def velocity_section(atoms, free):
    """Gaussian velocities in atomic units without a total momentum, at the requested temperature."""
    rng = random.Random(1)
    mass = [MASS[a[0]]*AMU for a in atoms]
    v = [[rng.gauss(0, 1)/m**0.5 if f else 0.0 for _ in range(3)] for m, f in zip(mass, free)]
    for k in range(3):
        mean = sum(m*x[k] for m, x in zip(mass, v))/sum(m for m, f in zip(mass, free) if f)
        for x, f in zip(v, free):
            x[k] -= mean if f else 0.0
    kinetic = sum(0.5*m*sum(y*y for y in x) for m, x in zip(mass, v))
    scale = ((3*sum(free) - (3 if all(free) else 0))*0.5*KB*c.TEMPERATURE/kinetic)**0.5
    return "    &VELOCITY\n" + "".join("      " + " ".join(f"{scale*y:18.12E}" for y in x) + "\n" for x in v) + "    &END VELOCITY\n"


def uo2_input(folder, fractions, dynamics, start, steps, run_type="MD"):
    atoms, cell, _ = b.uo2()
    u, o = c.MASS_FRACTIONS[fractions]
    head, tail = b.UO2_FORCE_FIELD.replace("MASS_FRACTION 0.1", f"MASS_FRACTION {u}", 1).split("&SHELL O")
    force_field = head + "&SHELL O" + tail.replace("MASS_FRACTION 0.2", f"MASS_FRACTION {o}")
    ensemble, thermostat, constraint = c.DYNAMICS[dynamics]
    free = [not (constraint and i < 24) for i in range(len(atoms))]
    prepared = f"../../../prepared/{fractions}"
    external = {"restart": f"&EXT_RESTART\n  RESTART_FILE_NAME {prepared}/run-1.restart\n  RESTART_COUNTERS F\n  RESTART_THERMOSTAT F\n&END EXT_RESTART\n",
                "restart_positions_only": f"&EXT_RESTART\n  RESTART_DEFAULT F\n  RESTART_FILE_NAME {prepared}/run-1.restart\n  RESTART_POS T\n&END EXT_RESTART\n",
                }.get(start, "")
    vibrational = (f"    INITIALIZATION_METHOD VIBRATIONAL\n    &INITIAL_VIBRATION\n      VIB_EIGS_FILE_NAME {prepared}/run-VIBRATIONS-1.eig\n    &END INITIAL_VIBRATION\n"
                   if start == "vibrational" else "")
    motion = f"""&MOTION
{constraint}  &MD
    ENSEMBLE {ensemble}
    STEPS {steps}
    TIMESTEP 0.5
    TEMPERATURE {c.TEMPERATURE}
{vibrational}{thermostat}    &PRINT
      &PROGRAM_RUN_INFO
        &EACH
          MD 100
        &END EACH
      &END PROGRAM_RUN_INFO
      &SHELL_ENERGY
      &END SHELL_ENERGY
    &END PRINT
  &END MD
{SHELL_OPT if start == "shell_opt" else ""}  &PRINT
    &TRAJECTORY
      &EACH
        MD {steps}
      &END EACH
    &END TRAJECTORY
    &RESTART {"ON" if start == "prepare" else "OFF"}
      &EACH
        MD {steps}
      &END EACH
    &END RESTART
    &RESTART_HISTORY OFF
    &END RESTART_HISTORY
  &END PRINT
&END MOTION
""" if run_type == "MD" else """&VIBRATIONAL_ANALYSIS
  DX 0.01
  FULLY_PERIODIC T
  &PRINT
    &CARTESIAN_EIGS
    &END CARTESIAN_EIGS
  &END PRINT
&END VIBRATIONAL_ANALYSIS
"""
    folder.mkdir(parents=True, exist_ok=True)
    (folder/"run.inp").write_text(f"""&GLOBAL
  PROJECT run
  RUN_TYPE {run_type}
  PRINT_LEVEL LOW
&END GLOBAL
{external}{motion}&FORCE_EVAL
  METHOD FIST
  STRESS_TENSOR ANALYTICAL
  &MM
    &FORCEFIELD
{force_field}    &END FORCEFIELD
    &POISSON
{b.SPME}    &END POISSON
  &END MM
  &SUBSYS
    &CELL
      ABC {cell[0]} {cell[1]} {cell[2]}
    &END CELL
    &COORD
{"".join(f"      {n:2s} {x:14.8f} {y:14.8f} {z:14.8f}" + chr(10) for n, x, y, z in atoms)}    &END COORD
{velocity_section(atoms, free) if start in ("velocity_input", "prepare") else ""}    &TOPOLOGY
      CONNECTIVITY OFF
    &END TOPOLOGY
  &END SUBSYS
&END FORCE_EVAL
""")


if __name__ == "__main__":
    for case in c.all_cases():
        for kind, steps in (("long", c.STEPS), ("short", c.SHORT_STEPS)):
            uo2_input(pathlib.Path(f"runs_{kind}")/"__".join(case), *case, steps)
    for fractions in c.MASS_FRACTIONS:
        # 0.5 ps NVT from given velocities, writes run-1.restart; vibrational modes of the same structure
        uo2_input(pathlib.Path("runs_prepare")/f"restart__{fractions}", fractions, "NVT", "prepare", 1000)
        uo2_input(pathlib.Path("runs_prepare")/f"modes__{fractions}", fractions, "NVE", "modes", 0, "VIBRATIONAL_ANALYSIS")
    for name in c.CONTROLS:
        b.write(name)
    pathlib.Path("runs").rename("runs_control")
