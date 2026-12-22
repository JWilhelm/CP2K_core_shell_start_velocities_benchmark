#!/usr/bin/env python3
"""Evaluate all outputs with the criteria of cases.py and write table_all_cases.md.  Usage: make_table.py"""
import pathlib
import cases as c

BUILDS = ["current_master", "pull_request"]


def energies(folder):
    """Step, time, kinetic energy, temperature, potential energy, conserved quantity (without the used time); None if the run failed."""
    if not (folder/"exit_code").exists() or (folder/"exit_code").read_text().strip() != "0":
        return None
    return [[float(x) for x in l.split()[:6]] for l in (folder/"run-1.ener").read_text().splitlines()[1:]]


def mean_temperature(energy):
    last = [e[3] for e in energy if e[0] > c.STEPS/2]
    return sum(last)/len(last)


def identical(folders):
    """The same exit code, energies (without the used time) and final positions; also for two runs that stop at the same step."""
    if not all((f/"run-1.ener").exists() for f in folders):
        return False
    a, b = ([l.split()[:6] for l in (f/"run-1.ener").read_text().splitlines()[1:]] for f in folders)
    return a == b and all((folders[0]/n).read_bytes() == (folders[1]/n).read_bytes() for n in ("exit_code", "run-pos-1.xyz"))


def main():
    count, long_rows, short_rows = {}, [], []

    def judge(key, ok):
        right, total = count.get(key, (0, 0))
        count[key] = (right + bool(ok), total + 1)
        return "right" if ok else "WRONG"

    for case in c.all_cases():
        fractions, dynamics, start = case
        kind = "controls" if c.STARTS.get(start) else "test cases"
        for runs, ranks in (("long", 1), ("short", 2), ("short", 4), ("short", 1)):
            folders = [pathlib.Path(f"results_{n}/{runs}_{ranks}_ranks")/"__".join(case) for n in BUILDS]
            row = f"| {fractions} | {dynamics} | {start} | {ranks} |"
            for name, folder in zip(BUILDS, folders):
                energy = energies(folder)
                if energy is None:
                    row += " run failed | |" + (" |" if runs == "long" else "") + f" {judge((runs, kind, name), False)} |"
                    continue
                ok = abs(energy[1][3]/energy[0][3] - 1) <= c.START_TOLERANCE
                row += f" {energy[0][3]:.1f} | {energy[1][3]:.2f} |"
                if runs == "long":
                    mean = mean_temperature(energy)
                    expected = c.TEMPERATURE
                    if dynamics.startswith(("NVE", "NPE")):
                        relaxed = energies(folder.parent/"__".join((fractions, dynamics, "shell_opt")))
                        expected = mean_temperature(relaxed) if start == "generated" and relaxed else mean
                    ok = ok and abs(mean/expected - 1) <= c.MEAN_TOLERANCE
                    row += f" {mean:.1f} |"
                row += f" {judge((runs, kind, name), ok)} |"
            if kind == "controls":
                row += " identical |" if identical(folders) else " DIFFERENT |"
                judge(("identical in both builds", kind, runs), identical(folders))
            else:
                row += " |"
            (long_rows if runs == "long" else short_rows).append(row)
    text = ["# All test cases", "", "T in K at step 0 and step 1, mean of the last 0.5 ps.", "", "## 1 ps, 1 MPI rank", "",
            "| fractions | dynamics | start | MPI ranks |" + "".join(f" {n}: step 0 | step 1 | mean | |" for n in BUILDS) + " both builds |", "|" + "---|"*13]
    text += long_rows + ["", "## 20 steps, 1, 2 and 4 MPI ranks", "", "| fractions | dynamics | start | MPI ranks |"
                         + "".join(f" {n}: step 0 | step 1 | |" for n in BUILDS) + " both builds |", "|" + "---|"*11] + sorted(short_rows)
    text += ["", "## Without the core-shell model", ""]
    for name in c.CONTROLS:
        same = identical([pathlib.Path(f"results_{n}/control_1_ranks")/name for n in BUILDS])
        text.append(f"- {name}: {'identical' if same else 'DIFFERENT'}")
        judge(("identical in both builds", "without the core-shell model", "1 rank"), same)
    pathlib.Path("table_all_cases.md").write_text("\n".join(text) + "\n")
    for key, (right, total) in count.items():
        print(", ".join(key) + f": {right} of {total}")


if __name__ == "__main__":
    main()
