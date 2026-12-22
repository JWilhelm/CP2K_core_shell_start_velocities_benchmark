# All test cases

T in K at step 0 and step 1, mean of the last 0.5 ps.

## 1 ps, 1 MPI rank

| fractions | dynamics | start | MPI ranks | current_master: step 0 | step 1 | mean | | pull_request: step 0 | step 1 | mean | | both builds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fractions_0.1_0.2 | NVE | generated | 1 | 300.0 | 0.08 | 14.2 | WRONG | 300.0 | 298.76 | 160.0 | right | |
| fractions_0.1_0.2 | NVE | restart_positions_only | 1 | 300.0 | 0.60 | 150.0 | WRONG | 300.0 | 302.18 | 294.9 | right | |
| fractions_0.1_0.2 | NVE | shell_opt | 1 | 300.0 | 299.23 | 159.8 | right | 300.0 | 299.23 | 159.8 | right | identical |
| fractions_0.1_0.2 | NVE | velocity_input | 1 | 300.0 | 299.66 | 160.3 | right | 300.0 | 299.66 | 160.3 | right | identical |
| fractions_0.1_0.2 | NVE | restart | 1 | 248.0 | 246.37 | 275.8 | right | 248.0 | 246.37 | 275.8 | right | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | generated | 1 | 300.0 | 0.08 | 8.0 | WRONG | 300.0 | 300.05 | 155.8 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | restart_positions_only | 1 | 300.0 | 0.75 | 165.2 | WRONG | 300.0 | 299.23 | 311.8 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | shell_opt | 1 | 300.0 | 299.59 | 155.3 | right | 300.0 | 299.59 | 155.3 | right | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | velocity_input | 1 | 304.2 | 304.61 | 157.6 | right | 304.2 | 304.61 | 157.6 | right | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | restart | 1 | run failed | | | WRONG | run failed | | | WRONG | identical |
| fractions_0.1_0.2 | NPE_I | generated | 1 | 300.0 | 0.08 | 14.2 | WRONG | 300.0 | 299.88 | 158.2 | right | |
| fractions_0.1_0.2 | NPE_I | restart_positions_only | 1 | 300.0 | 0.60 | 150.1 | WRONG | 300.0 | 301.37 | 294.9 | right | |
| fractions_0.1_0.2 | NPE_I | shell_opt | 1 | 300.0 | 299.78 | 158.0 | right | 300.0 | 299.78 | 158.0 | right | identical |
| fractions_0.1_0.2 | NPE_I | velocity_input | 1 | 300.0 | 299.62 | 158.7 | right | 300.0 | 299.62 | 158.7 | right | identical |
| fractions_0.1_0.2 | NPE_I | restart | 1 | 248.0 | 246.34 | 275.6 | right | 248.0 | 246.34 | 275.6 | right | identical |
| fractions_0.1_0.2 | NPE_F | generated | 1 | 300.0 | 0.08 | 14.9 | WRONG | 300.0 | 298.96 | 156.5 | right | |
| fractions_0.1_0.2 | NPE_F | restart_positions_only | 1 | 300.0 | 0.60 | 151.7 | WRONG | 300.0 | 298.71 | 292.1 | right | |
| fractions_0.1_0.2 | NPE_F | shell_opt | 1 | 300.0 | 299.37 | 156.3 | right | 300.0 | 299.37 | 156.3 | right | identical |
| fractions_0.1_0.2 | NPE_F | velocity_input | 1 | 300.0 | 299.61 | 158.1 | right | 300.0 | 299.61 | 158.1 | right | identical |
| fractions_0.1_0.2 | NPE_F | restart | 1 | 248.0 | 246.32 | 274.6 | right | 248.0 | 246.32 | 274.6 | right | identical |
| fractions_0.1_0.2 | NVT | generated | 1 | 300.0 | 300.28 | 278.3 | right | 300.0 | 300.28 | 278.3 | right | |
| fractions_0.1_0.2 | NVT | restart_positions_only | 1 | 300.0 | 303.70 | 282.1 | right | 300.0 | 303.70 | 282.1 | right | |
| fractions_0.1_0.2 | NVT | shell_opt | 1 | 300.0 | 300.75 | 278.2 | right | 300.0 | 300.75 | 278.2 | right | identical |
| fractions_0.1_0.2 | NVT | velocity_input | 1 | 300.0 | 301.18 | 278.5 | right | 300.0 | 301.18 | 278.5 | right | identical |
| fractions_0.1_0.2 | NVT | restart | 1 | 248.0 | 248.01 | 282.0 | right | 248.0 | 248.01 | 282.0 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | generated | 1 | 300.0 | 300.28 | 275.7 | right | 300.0 | 300.28 | 275.7 | right | |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | restart_positions_only | 1 | 300.0 | 303.70 | 279.1 | right | 300.0 | 303.70 | 279.1 | right | |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | shell_opt | 1 | 300.0 | 300.75 | 275.8 | right | 300.0 | 300.75 | 275.8 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | velocity_input | 1 | 300.0 | 301.18 | 275.9 | right | 300.0 | 301.18 | 275.9 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | restart | 1 | 248.0 | 248.01 | 279.2 | right | 248.0 | 248.01 | 279.2 | right | identical |
| fractions_0.1_0.2 | NPT_I | generated | 1 | 300.0 | 301.41 | 277.5 | right | 300.0 | 301.41 | 277.5 | right | |
| fractions_0.1_0.2 | NPT_I | restart_positions_only | 1 | 300.0 | 302.89 | 284.7 | right | 300.0 | 302.89 | 284.7 | right | |
| fractions_0.1_0.2 | NPT_I | shell_opt | 1 | 300.0 | 301.30 | 276.9 | right | 300.0 | 301.30 | 276.9 | right | identical |
| fractions_0.1_0.2 | NPT_I | velocity_input | 1 | 300.0 | 301.15 | 277.9 | right | 300.0 | 301.15 | 277.9 | right | identical |
| fractions_0.1_0.2 | NPT_I | restart | 1 | 248.0 | 247.98 | 284.7 | right | 248.0 | 247.98 | 284.7 | right | identical |
| fractions_0.1_0.2 | NPT_F | generated | 1 | 300.0 | 300.48 | 275.3 | right | 300.0 | 300.48 | 275.3 | right | |
| fractions_0.1_0.2 | NPT_F | restart_positions_only | 1 | 300.0 | 300.23 | 283.8 | right | 300.0 | 300.23 | 283.8 | right | |
| fractions_0.1_0.2 | NPT_F | shell_opt | 1 | 300.0 | 300.89 | 275.3 | right | 300.0 | 300.89 | 275.3 | right | identical |
| fractions_0.1_0.2 | NPT_F | velocity_input | 1 | 300.0 | 301.13 | 277.4 | right | 300.0 | 301.13 | 277.4 | right | identical |
| fractions_0.1_0.2 | NPT_F | restart | 1 | 248.0 | 247.96 | 284.5 | right | 248.0 | 247.96 | 284.5 | right | identical |
| fractions_0.01_0.1 | NVE | generated | 1 | 300.0 | 0.07 | 14.1 | WRONG | 300.0 | 298.79 | 163.2 | right | |
| fractions_0.01_0.1 | NVE | restart_positions_only | 1 | 300.0 | 0.63 | 158.1 | WRONG | 300.0 | 301.84 | 307.0 | right | |
| fractions_0.01_0.1 | NVE | shell_opt | 1 | 300.0 | 299.24 | 163.2 | right | 300.0 | 299.24 | 163.2 | right | identical |
| fractions_0.01_0.1 | NVE | velocity_input | 1 | 300.0 | 299.65 | 163.6 | right | 300.0 | 299.65 | 163.6 | right | identical |
| fractions_0.01_0.1 | NVE | restart | 1 | 234.3 | 233.72 | 276.7 | right | 234.3 | 233.72 | 276.7 | right | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | generated | 1 | 300.0 | 0.07 | 7.8 | WRONG | 300.0 | 300.03 | 156.6 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | restart_positions_only | 1 | 300.0 | 0.81 | 172.5 | WRONG | 300.0 | 298.33 | 321.6 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | shell_opt | 1 | 300.0 | 299.59 | 156.4 | right | 300.0 | 299.59 | 156.4 | right | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | velocity_input | 1 | 304.2 | 304.59 | 158.8 | right | 304.2 | 304.59 | 158.8 | right | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | restart | 1 | run failed | | | WRONG | run failed | | | WRONG | identical |
| fractions_0.01_0.1 | NPE_I | generated | 1 | 300.0 | 0.07 | 14.1 | WRONG | 300.0 | 299.87 | 162.1 | right | |
| fractions_0.01_0.1 | NPE_I | restart_positions_only | 1 | 300.0 | 0.63 | 157.4 | WRONG | 300.0 | 300.94 | 305.7 | right | |
| fractions_0.01_0.1 | NPE_I | shell_opt | 1 | 300.0 | 299.78 | 162.1 | right | 300.0 | 299.78 | 162.1 | right | identical |
| fractions_0.01_0.1 | NPE_I | velocity_input | 1 | 300.0 | 299.62 | 162.4 | right | 300.0 | 299.62 | 162.4 | right | identical |
| fractions_0.01_0.1 | NPE_I | restart | 1 | 234.3 | 233.69 | 275.7 | right | 234.3 | 233.69 | 275.7 | right | identical |
| fractions_0.01_0.1 | NPE_F | generated | 1 | 300.0 | 0.07 | 14.8 | WRONG | 300.0 | 299.00 | 159.8 | right | |
| fractions_0.01_0.1 | NPE_F | restart_positions_only | 1 | 300.0 | 0.63 | 158.4 | WRONG | 300.0 | 297.69 | 302.1 | right | |
| fractions_0.01_0.1 | NPE_F | shell_opt | 1 | 300.0 | 299.38 | 159.9 | right | 300.0 | 299.38 | 159.9 | right | identical |
| fractions_0.01_0.1 | NPE_F | velocity_input | 1 | 300.0 | 299.60 | 162.0 | right | 300.0 | 299.60 | 162.0 | right | identical |
| fractions_0.01_0.1 | NPE_F | restart | 1 | 234.3 | 233.67 | 274.4 | right | 234.3 | 233.67 | 274.4 | right | identical |
| fractions_0.01_0.1 | NVT | generated | 1 | 300.0 | 300.31 | 278.9 | right | 300.0 | 300.31 | 278.9 | right | |
| fractions_0.01_0.1 | NVT | restart_positions_only | 1 | 300.0 | 303.36 | 282.4 | right | 300.0 | 303.36 | 282.4 | right | |
| fractions_0.01_0.1 | NVT | shell_opt | 1 | 300.0 | 300.76 | 278.9 | right | 300.0 | 300.76 | 278.9 | right | identical |
| fractions_0.01_0.1 | NVT | velocity_input | 1 | 300.0 | 301.17 | 279.1 | right | 300.0 | 301.17 | 279.1 | right | identical |
| fractions_0.01_0.1 | NVT | restart | 1 | 234.3 | 235.38 | 281.8 | right | 234.3 | 235.38 | 281.8 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | generated | 1 | 300.0 | 300.31 | 278.6 | right | 300.0 | 300.31 | 278.6 | right | |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | restart_positions_only | 1 | 300.0 | 303.36 | 281.9 | right | 300.0 | 303.36 | 281.9 | right | |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | shell_opt | 1 | 300.0 | 300.76 | 278.8 | right | 300.0 | 300.76 | 278.8 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | velocity_input | 1 | 300.0 | 301.17 | 278.8 | right | 300.0 | 301.17 | 278.8 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | restart | 1 | 234.3 | 235.38 | 281.4 | right | 234.3 | 235.38 | 281.4 | right | identical |
| fractions_0.01_0.1 | NPT_I | generated | 1 | 300.0 | 301.39 | 278.1 | right | 300.0 | 301.39 | 278.1 | right | |
| fractions_0.01_0.1 | NPT_I | restart_positions_only | 1 | 300.0 | 302.47 | 284.7 | right | 300.0 | 302.47 | 284.7 | right | |
| fractions_0.01_0.1 | NPT_I | shell_opt | 1 | 300.0 | 301.30 | 277.8 | right | 300.0 | 301.30 | 277.8 | right | identical |
| fractions_0.01_0.1 | NPT_I | velocity_input | 1 | 300.0 | 301.14 | 279.0 | right | 300.0 | 301.14 | 279.0 | right | identical |
| fractions_0.01_0.1 | NPT_I | restart | 1 | 234.3 | 235.35 | 283.6 | right | 234.3 | 235.35 | 283.6 | right | identical |
| fractions_0.01_0.1 | NPT_F | generated | 1 | 300.0 | 300.52 | 275.4 | right | 300.0 | 300.52 | 275.4 | right | |
| fractions_0.01_0.1 | NPT_F | restart_positions_only | 1 | 300.0 | 299.21 | 282.7 | right | 300.0 | 299.21 | 282.7 | right | |
| fractions_0.01_0.1 | NPT_F | shell_opt | 1 | 300.0 | 300.90 | 275.4 | right | 300.0 | 300.90 | 275.4 | right | identical |
| fractions_0.01_0.1 | NPT_F | velocity_input | 1 | 300.0 | 301.12 | 278.0 | right | 300.0 | 301.12 | 278.0 | right | identical |
| fractions_0.01_0.1 | NPT_F | restart | 1 | 234.3 | 235.33 | 283.4 | right | 234.3 | 235.33 | 283.4 | right | identical |
| fractions_0.1_0.2 | NVE | vibrational | 1 | run failed | | | WRONG | 313.6 | 312.44 | 168.7 | right | |
| fractions_0.01_0.1 | NVE | vibrational | 1 | run failed | | | WRONG | 313.6 | 312.47 | 171.4 | right | |

## 20 steps, 1, 2 and 4 MPI ranks

| fractions | dynamics | start | MPI ranks | current_master: step 0 | step 1 | | pull_request: step 0 | step 1 | | both builds |
|---|---|---|---|---|---|---|---|---|---|---|
| fractions_0.01_0.1 | NPE_F | generated | 1 | 300.0 | 0.07 | WRONG | 300.0 | 299.00 | right | |
| fractions_0.01_0.1 | NPE_F | generated | 2 | 300.0 | 0.07 | WRONG | 300.0 | 299.00 | right | |
| fractions_0.01_0.1 | NPE_F | generated | 4 | 300.0 | 0.07 | WRONG | 300.0 | 299.00 | right | |
| fractions_0.01_0.1 | NPE_F | restart | 1 | 234.3 | 233.67 | right | 234.3 | 233.67 | right | identical |
| fractions_0.01_0.1 | NPE_F | restart | 2 | 234.3 | 233.67 | right | 234.3 | 233.67 | right | identical |
| fractions_0.01_0.1 | NPE_F | restart | 4 | 234.3 | 233.67 | right | 234.3 | 233.67 | right | identical |
| fractions_0.01_0.1 | NPE_F | restart_positions_only | 1 | 300.0 | 0.63 | WRONG | 300.0 | 297.69 | right | |
| fractions_0.01_0.1 | NPE_F | restart_positions_only | 2 | 300.0 | 0.63 | WRONG | 300.0 | 297.69 | right | |
| fractions_0.01_0.1 | NPE_F | restart_positions_only | 4 | 300.0 | 0.63 | WRONG | 300.0 | 297.69 | right | |
| fractions_0.01_0.1 | NPE_F | shell_opt | 1 | 300.0 | 299.38 | right | 300.0 | 299.38 | right | identical |
| fractions_0.01_0.1 | NPE_F | shell_opt | 2 | 300.0 | 299.38 | right | 300.0 | 299.38 | right | identical |
| fractions_0.01_0.1 | NPE_F | shell_opt | 4 | 300.0 | 299.38 | right | 300.0 | 299.38 | right | identical |
| fractions_0.01_0.1 | NPE_F | velocity_input | 1 | 300.0 | 299.60 | right | 300.0 | 299.60 | right | identical |
| fractions_0.01_0.1 | NPE_F | velocity_input | 2 | 300.0 | 299.60 | right | 300.0 | 299.60 | right | identical |
| fractions_0.01_0.1 | NPE_F | velocity_input | 4 | 300.0 | 299.60 | right | 300.0 | 299.60 | right | identical |
| fractions_0.01_0.1 | NPE_I | generated | 1 | 300.0 | 0.07 | WRONG | 300.0 | 299.87 | right | |
| fractions_0.01_0.1 | NPE_I | generated | 2 | 300.0 | 0.07 | WRONG | 300.0 | 299.87 | right | |
| fractions_0.01_0.1 | NPE_I | generated | 4 | 300.0 | 0.07 | WRONG | 300.0 | 299.87 | right | |
| fractions_0.01_0.1 | NPE_I | restart | 1 | 234.3 | 233.69 | right | 234.3 | 233.69 | right | identical |
| fractions_0.01_0.1 | NPE_I | restart | 2 | 234.3 | 233.69 | right | 234.3 | 233.69 | right | identical |
| fractions_0.01_0.1 | NPE_I | restart | 4 | 234.3 | 233.69 | right | 234.3 | 233.69 | right | identical |
| fractions_0.01_0.1 | NPE_I | restart_positions_only | 1 | 300.0 | 0.63 | WRONG | 300.0 | 300.94 | right | |
| fractions_0.01_0.1 | NPE_I | restart_positions_only | 2 | 300.0 | 0.63 | WRONG | 300.0 | 300.94 | right | |
| fractions_0.01_0.1 | NPE_I | restart_positions_only | 4 | 300.0 | 0.63 | WRONG | 300.0 | 300.94 | right | |
| fractions_0.01_0.1 | NPE_I | shell_opt | 1 | 300.0 | 299.78 | right | 300.0 | 299.78 | right | identical |
| fractions_0.01_0.1 | NPE_I | shell_opt | 2 | 300.0 | 299.78 | right | 300.0 | 299.78 | right | identical |
| fractions_0.01_0.1 | NPE_I | shell_opt | 4 | 300.0 | 299.78 | right | 300.0 | 299.78 | right | identical |
| fractions_0.01_0.1 | NPE_I | velocity_input | 1 | 300.0 | 299.62 | right | 300.0 | 299.62 | right | identical |
| fractions_0.01_0.1 | NPE_I | velocity_input | 2 | 300.0 | 299.62 | right | 300.0 | 299.62 | right | identical |
| fractions_0.01_0.1 | NPE_I | velocity_input | 4 | 300.0 | 299.62 | right | 300.0 | 299.62 | right | identical |
| fractions_0.01_0.1 | NPT_F | generated | 1 | 300.0 | 300.52 | right | 300.0 | 300.52 | right | |
| fractions_0.01_0.1 | NPT_F | generated | 2 | 300.0 | 300.52 | right | 300.0 | 300.52 | right | |
| fractions_0.01_0.1 | NPT_F | generated | 4 | 300.0 | 300.52 | right | 300.0 | 300.52 | right | |
| fractions_0.01_0.1 | NPT_F | restart | 1 | 234.3 | 235.33 | right | 234.3 | 235.33 | right | identical |
| fractions_0.01_0.1 | NPT_F | restart | 2 | 234.3 | 235.33 | right | 234.3 | 235.33 | right | identical |
| fractions_0.01_0.1 | NPT_F | restart | 4 | 234.3 | 235.33 | right | 234.3 | 235.33 | right | identical |
| fractions_0.01_0.1 | NPT_F | restart_positions_only | 1 | 300.0 | 299.21 | right | 300.0 | 299.21 | right | |
| fractions_0.01_0.1 | NPT_F | restart_positions_only | 2 | 300.0 | 299.21 | right | 300.0 | 299.21 | right | |
| fractions_0.01_0.1 | NPT_F | restart_positions_only | 4 | 300.0 | 299.21 | right | 300.0 | 299.21 | right | |
| fractions_0.01_0.1 | NPT_F | shell_opt | 1 | 300.0 | 300.90 | right | 300.0 | 300.90 | right | identical |
| fractions_0.01_0.1 | NPT_F | shell_opt | 2 | 300.0 | 300.90 | right | 300.0 | 300.90 | right | identical |
| fractions_0.01_0.1 | NPT_F | shell_opt | 4 | 300.0 | 300.90 | right | 300.0 | 300.90 | right | identical |
| fractions_0.01_0.1 | NPT_F | velocity_input | 1 | 300.0 | 301.12 | right | 300.0 | 301.12 | right | identical |
| fractions_0.01_0.1 | NPT_F | velocity_input | 2 | 300.0 | 301.12 | right | 300.0 | 301.12 | right | identical |
| fractions_0.01_0.1 | NPT_F | velocity_input | 4 | 300.0 | 301.12 | right | 300.0 | 301.12 | right | identical |
| fractions_0.01_0.1 | NPT_I | generated | 1 | 300.0 | 301.39 | right | 300.0 | 301.39 | right | |
| fractions_0.01_0.1 | NPT_I | generated | 2 | 300.0 | 301.39 | right | 300.0 | 301.39 | right | |
| fractions_0.01_0.1 | NPT_I | generated | 4 | 300.0 | 301.39 | right | 300.0 | 301.39 | right | |
| fractions_0.01_0.1 | NPT_I | restart | 1 | 234.3 | 235.35 | right | 234.3 | 235.35 | right | identical |
| fractions_0.01_0.1 | NPT_I | restart | 2 | 234.3 | 235.35 | right | 234.3 | 235.35 | right | identical |
| fractions_0.01_0.1 | NPT_I | restart | 4 | 234.3 | 235.35 | right | 234.3 | 235.35 | right | identical |
| fractions_0.01_0.1 | NPT_I | restart_positions_only | 1 | 300.0 | 302.47 | right | 300.0 | 302.47 | right | |
| fractions_0.01_0.1 | NPT_I | restart_positions_only | 2 | 300.0 | 302.47 | right | 300.0 | 302.47 | right | |
| fractions_0.01_0.1 | NPT_I | restart_positions_only | 4 | 300.0 | 302.47 | right | 300.0 | 302.47 | right | |
| fractions_0.01_0.1 | NPT_I | shell_opt | 1 | 300.0 | 301.30 | right | 300.0 | 301.30 | right | identical |
| fractions_0.01_0.1 | NPT_I | shell_opt | 2 | 300.0 | 301.30 | right | 300.0 | 301.30 | right | identical |
| fractions_0.01_0.1 | NPT_I | shell_opt | 4 | 300.0 | 301.30 | right | 300.0 | 301.30 | right | identical |
| fractions_0.01_0.1 | NPT_I | velocity_input | 1 | 300.0 | 301.14 | right | 300.0 | 301.14 | right | identical |
| fractions_0.01_0.1 | NPT_I | velocity_input | 2 | 300.0 | 301.14 | right | 300.0 | 301.14 | right | identical |
| fractions_0.01_0.1 | NPT_I | velocity_input | 4 | 300.0 | 301.14 | right | 300.0 | 301.14 | right | identical |
| fractions_0.01_0.1 | NVE | generated | 1 | 300.0 | 0.07 | WRONG | 300.0 | 298.79 | right | |
| fractions_0.01_0.1 | NVE | generated | 2 | 300.0 | 0.07 | WRONG | 300.0 | 298.79 | right | |
| fractions_0.01_0.1 | NVE | generated | 4 | 300.0 | 0.07 | WRONG | 300.0 | 298.79 | right | |
| fractions_0.01_0.1 | NVE | restart | 1 | 234.3 | 233.72 | right | 234.3 | 233.72 | right | identical |
| fractions_0.01_0.1 | NVE | restart | 2 | 234.3 | 233.72 | right | 234.3 | 233.72 | right | identical |
| fractions_0.01_0.1 | NVE | restart | 4 | 234.3 | 233.72 | right | 234.3 | 233.72 | right | identical |
| fractions_0.01_0.1 | NVE | restart_positions_only | 1 | 300.0 | 0.63 | WRONG | 300.0 | 301.84 | right | |
| fractions_0.01_0.1 | NVE | restart_positions_only | 2 | 300.0 | 0.63 | WRONG | 300.0 | 301.84 | right | |
| fractions_0.01_0.1 | NVE | restart_positions_only | 4 | 300.0 | 0.63 | WRONG | 300.0 | 301.84 | right | |
| fractions_0.01_0.1 | NVE | shell_opt | 1 | 300.0 | 299.24 | right | 300.0 | 299.24 | right | identical |
| fractions_0.01_0.1 | NVE | shell_opt | 2 | 300.0 | 299.24 | right | 300.0 | 299.24 | right | identical |
| fractions_0.01_0.1 | NVE | shell_opt | 4 | 300.0 | 299.24 | right | 300.0 | 299.24 | right | identical |
| fractions_0.01_0.1 | NVE | velocity_input | 1 | 300.0 | 299.65 | right | 300.0 | 299.65 | right | identical |
| fractions_0.01_0.1 | NVE | velocity_input | 2 | 300.0 | 299.65 | right | 300.0 | 299.65 | right | identical |
| fractions_0.01_0.1 | NVE | velocity_input | 4 | 300.0 | 299.65 | right | 300.0 | 299.65 | right | identical |
| fractions_0.01_0.1 | NVE | vibrational | 1 | run failed | | WRONG | 313.6 | 312.47 | right | |
| fractions_0.01_0.1 | NVE | vibrational | 2 | run failed | | WRONG | 313.6 | 312.47 | right | |
| fractions_0.01_0.1 | NVE | vibrational | 4 | run failed | | WRONG | 313.6 | 312.47 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | generated | 1 | 300.0 | 0.07 | WRONG | 300.0 | 300.03 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | generated | 2 | 300.0 | 0.07 | WRONG | 300.0 | 300.03 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | generated | 4 | 300.0 | 0.07 | WRONG | 300.0 | 300.03 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | restart | 1 | 230.8 | 312.93 | WRONG | 230.8 | 312.93 | WRONG | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | restart | 2 | 230.8 | 312.93 | WRONG | 230.8 | 312.93 | WRONG | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | restart | 4 | 230.8 | 312.93 | WRONG | 230.8 | 312.93 | WRONG | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | restart_positions_only | 1 | 300.0 | 0.81 | WRONG | 300.0 | 298.33 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | restart_positions_only | 2 | 300.0 | 0.81 | WRONG | 300.0 | 298.33 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | restart_positions_only | 4 | 300.0 | 0.81 | WRONG | 300.0 | 298.33 | right | |
| fractions_0.01_0.1 | NVE_fixed_atoms | shell_opt | 1 | 300.0 | 299.59 | right | 300.0 | 299.59 | right | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | shell_opt | 2 | 300.0 | 299.59 | right | 300.0 | 299.59 | right | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | shell_opt | 4 | 300.0 | 299.59 | right | 300.0 | 299.59 | right | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | velocity_input | 1 | 304.2 | 304.59 | right | 304.2 | 304.59 | right | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | velocity_input | 2 | 304.2 | 304.59 | right | 304.2 | 304.59 | right | identical |
| fractions_0.01_0.1 | NVE_fixed_atoms | velocity_input | 4 | 304.2 | 304.59 | right | 304.2 | 304.59 | right | identical |
| fractions_0.01_0.1 | NVT | generated | 1 | 300.0 | 300.31 | right | 300.0 | 300.31 | right | |
| fractions_0.01_0.1 | NVT | generated | 2 | 300.0 | 300.31 | right | 300.0 | 300.31 | right | |
| fractions_0.01_0.1 | NVT | generated | 4 | 300.0 | 300.31 | right | 300.0 | 300.31 | right | |
| fractions_0.01_0.1 | NVT | restart | 1 | 234.3 | 235.38 | right | 234.3 | 235.38 | right | identical |
| fractions_0.01_0.1 | NVT | restart | 2 | 234.3 | 235.38 | right | 234.3 | 235.38 | right | identical |
| fractions_0.01_0.1 | NVT | restart | 4 | 234.3 | 235.38 | right | 234.3 | 235.38 | right | identical |
| fractions_0.01_0.1 | NVT | restart_positions_only | 1 | 300.0 | 303.36 | right | 300.0 | 303.36 | right | |
| fractions_0.01_0.1 | NVT | restart_positions_only | 2 | 300.0 | 303.36 | right | 300.0 | 303.36 | right | |
| fractions_0.01_0.1 | NVT | restart_positions_only | 4 | 300.0 | 303.36 | right | 300.0 | 303.36 | right | |
| fractions_0.01_0.1 | NVT | shell_opt | 1 | 300.0 | 300.76 | right | 300.0 | 300.76 | right | identical |
| fractions_0.01_0.1 | NVT | shell_opt | 2 | 300.0 | 300.76 | right | 300.0 | 300.76 | right | identical |
| fractions_0.01_0.1 | NVT | shell_opt | 4 | 300.0 | 300.76 | right | 300.0 | 300.76 | right | identical |
| fractions_0.01_0.1 | NVT | velocity_input | 1 | 300.0 | 301.17 | right | 300.0 | 301.17 | right | identical |
| fractions_0.01_0.1 | NVT | velocity_input | 2 | 300.0 | 301.17 | right | 300.0 | 301.17 | right | identical |
| fractions_0.01_0.1 | NVT | velocity_input | 4 | 300.0 | 301.17 | right | 300.0 | 301.17 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | generated | 1 | 300.0 | 300.31 | right | 300.0 | 300.31 | right | |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | generated | 2 | 300.0 | 300.31 | right | 300.0 | 300.31 | right | |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | generated | 4 | 300.0 | 300.31 | right | 300.0 | 300.31 | right | |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | restart | 1 | 234.3 | 235.38 | right | 234.3 | 235.38 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | restart | 2 | 234.3 | 235.38 | right | 234.3 | 235.38 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | restart | 4 | 234.3 | 235.38 | right | 234.3 | 235.38 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | restart_positions_only | 1 | 300.0 | 303.36 | right | 300.0 | 303.36 | right | |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | restart_positions_only | 2 | 300.0 | 303.36 | right | 300.0 | 303.36 | right | |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | restart_positions_only | 4 | 300.0 | 303.36 | right | 300.0 | 303.36 | right | |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | shell_opt | 1 | 300.0 | 300.76 | right | 300.0 | 300.76 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | shell_opt | 2 | 300.0 | 300.76 | right | 300.0 | 300.76 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | shell_opt | 4 | 300.0 | 300.76 | right | 300.0 | 300.76 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | velocity_input | 1 | 300.0 | 301.17 | right | 300.0 | 301.17 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | velocity_input | 2 | 300.0 | 301.17 | right | 300.0 | 301.17 | right | identical |
| fractions_0.01_0.1 | NVT_and_shell_thermostat | velocity_input | 4 | 300.0 | 301.17 | right | 300.0 | 301.17 | right | identical |
| fractions_0.1_0.2 | NPE_F | generated | 1 | 300.0 | 0.08 | WRONG | 300.0 | 298.96 | right | |
| fractions_0.1_0.2 | NPE_F | generated | 2 | 300.0 | 0.08 | WRONG | 300.0 | 298.96 | right | |
| fractions_0.1_0.2 | NPE_F | generated | 4 | 300.0 | 0.08 | WRONG | 300.0 | 298.96 | right | |
| fractions_0.1_0.2 | NPE_F | restart | 1 | 248.0 | 246.32 | right | 248.0 | 246.32 | right | identical |
| fractions_0.1_0.2 | NPE_F | restart | 2 | 248.0 | 246.32 | right | 248.0 | 246.32 | right | identical |
| fractions_0.1_0.2 | NPE_F | restart | 4 | 248.0 | 246.32 | right | 248.0 | 246.32 | right | identical |
| fractions_0.1_0.2 | NPE_F | restart_positions_only | 1 | 300.0 | 0.60 | WRONG | 300.0 | 298.71 | right | |
| fractions_0.1_0.2 | NPE_F | restart_positions_only | 2 | 300.0 | 0.60 | WRONG | 300.0 | 298.71 | right | |
| fractions_0.1_0.2 | NPE_F | restart_positions_only | 4 | 300.0 | 0.60 | WRONG | 300.0 | 298.71 | right | |
| fractions_0.1_0.2 | NPE_F | shell_opt | 1 | 300.0 | 299.37 | right | 300.0 | 299.37 | right | identical |
| fractions_0.1_0.2 | NPE_F | shell_opt | 2 | 300.0 | 299.37 | right | 300.0 | 299.37 | right | identical |
| fractions_0.1_0.2 | NPE_F | shell_opt | 4 | 300.0 | 299.37 | right | 300.0 | 299.37 | right | identical |
| fractions_0.1_0.2 | NPE_F | velocity_input | 1 | 300.0 | 299.61 | right | 300.0 | 299.61 | right | identical |
| fractions_0.1_0.2 | NPE_F | velocity_input | 2 | 300.0 | 299.61 | right | 300.0 | 299.61 | right | identical |
| fractions_0.1_0.2 | NPE_F | velocity_input | 4 | 300.0 | 299.61 | right | 300.0 | 299.61 | right | identical |
| fractions_0.1_0.2 | NPE_I | generated | 1 | 300.0 | 0.08 | WRONG | 300.0 | 299.88 | right | |
| fractions_0.1_0.2 | NPE_I | generated | 2 | 300.0 | 0.08 | WRONG | 300.0 | 299.88 | right | |
| fractions_0.1_0.2 | NPE_I | generated | 4 | 300.0 | 0.08 | WRONG | 300.0 | 299.88 | right | |
| fractions_0.1_0.2 | NPE_I | restart | 1 | 248.0 | 246.34 | right | 248.0 | 246.34 | right | identical |
| fractions_0.1_0.2 | NPE_I | restart | 2 | 248.0 | 246.34 | right | 248.0 | 246.34 | right | identical |
| fractions_0.1_0.2 | NPE_I | restart | 4 | 248.0 | 246.34 | right | 248.0 | 246.34 | right | identical |
| fractions_0.1_0.2 | NPE_I | restart_positions_only | 1 | 300.0 | 0.60 | WRONG | 300.0 | 301.37 | right | |
| fractions_0.1_0.2 | NPE_I | restart_positions_only | 2 | 300.0 | 0.60 | WRONG | 300.0 | 301.37 | right | |
| fractions_0.1_0.2 | NPE_I | restart_positions_only | 4 | 300.0 | 0.60 | WRONG | 300.0 | 301.37 | right | |
| fractions_0.1_0.2 | NPE_I | shell_opt | 1 | 300.0 | 299.78 | right | 300.0 | 299.78 | right | identical |
| fractions_0.1_0.2 | NPE_I | shell_opt | 2 | 300.0 | 299.78 | right | 300.0 | 299.78 | right | identical |
| fractions_0.1_0.2 | NPE_I | shell_opt | 4 | 300.0 | 299.78 | right | 300.0 | 299.78 | right | identical |
| fractions_0.1_0.2 | NPE_I | velocity_input | 1 | 300.0 | 299.62 | right | 300.0 | 299.62 | right | identical |
| fractions_0.1_0.2 | NPE_I | velocity_input | 2 | 300.0 | 299.62 | right | 300.0 | 299.62 | right | identical |
| fractions_0.1_0.2 | NPE_I | velocity_input | 4 | 300.0 | 299.62 | right | 300.0 | 299.62 | right | identical |
| fractions_0.1_0.2 | NPT_F | generated | 1 | 300.0 | 300.48 | right | 300.0 | 300.48 | right | |
| fractions_0.1_0.2 | NPT_F | generated | 2 | 300.0 | 300.48 | right | 300.0 | 300.48 | right | |
| fractions_0.1_0.2 | NPT_F | generated | 4 | 300.0 | 300.48 | right | 300.0 | 300.48 | right | |
| fractions_0.1_0.2 | NPT_F | restart | 1 | 248.0 | 247.96 | right | 248.0 | 247.96 | right | identical |
| fractions_0.1_0.2 | NPT_F | restart | 2 | 248.0 | 247.96 | right | 248.0 | 247.96 | right | identical |
| fractions_0.1_0.2 | NPT_F | restart | 4 | 248.0 | 247.96 | right | 248.0 | 247.96 | right | identical |
| fractions_0.1_0.2 | NPT_F | restart_positions_only | 1 | 300.0 | 300.23 | right | 300.0 | 300.23 | right | |
| fractions_0.1_0.2 | NPT_F | restart_positions_only | 2 | 300.0 | 300.23 | right | 300.0 | 300.23 | right | |
| fractions_0.1_0.2 | NPT_F | restart_positions_only | 4 | 300.0 | 300.23 | right | 300.0 | 300.23 | right | |
| fractions_0.1_0.2 | NPT_F | shell_opt | 1 | 300.0 | 300.89 | right | 300.0 | 300.89 | right | identical |
| fractions_0.1_0.2 | NPT_F | shell_opt | 2 | 300.0 | 300.89 | right | 300.0 | 300.89 | right | identical |
| fractions_0.1_0.2 | NPT_F | shell_opt | 4 | 300.0 | 300.89 | right | 300.0 | 300.89 | right | identical |
| fractions_0.1_0.2 | NPT_F | velocity_input | 1 | 300.0 | 301.13 | right | 300.0 | 301.13 | right | identical |
| fractions_0.1_0.2 | NPT_F | velocity_input | 2 | 300.0 | 301.13 | right | 300.0 | 301.13 | right | identical |
| fractions_0.1_0.2 | NPT_F | velocity_input | 4 | 300.0 | 301.13 | right | 300.0 | 301.13 | right | identical |
| fractions_0.1_0.2 | NPT_I | generated | 1 | 300.0 | 301.41 | right | 300.0 | 301.41 | right | |
| fractions_0.1_0.2 | NPT_I | generated | 2 | 300.0 | 301.41 | right | 300.0 | 301.41 | right | |
| fractions_0.1_0.2 | NPT_I | generated | 4 | 300.0 | 301.41 | right | 300.0 | 301.41 | right | |
| fractions_0.1_0.2 | NPT_I | restart | 1 | 248.0 | 247.98 | right | 248.0 | 247.98 | right | identical |
| fractions_0.1_0.2 | NPT_I | restart | 2 | 248.0 | 247.98 | right | 248.0 | 247.98 | right | identical |
| fractions_0.1_0.2 | NPT_I | restart | 4 | 248.0 | 247.98 | right | 248.0 | 247.98 | right | identical |
| fractions_0.1_0.2 | NPT_I | restart_positions_only | 1 | 300.0 | 302.89 | right | 300.0 | 302.89 | right | |
| fractions_0.1_0.2 | NPT_I | restart_positions_only | 2 | 300.0 | 302.89 | right | 300.0 | 302.89 | right | |
| fractions_0.1_0.2 | NPT_I | restart_positions_only | 4 | 300.0 | 302.89 | right | 300.0 | 302.89 | right | |
| fractions_0.1_0.2 | NPT_I | shell_opt | 1 | 300.0 | 301.30 | right | 300.0 | 301.30 | right | identical |
| fractions_0.1_0.2 | NPT_I | shell_opt | 2 | 300.0 | 301.30 | right | 300.0 | 301.30 | right | identical |
| fractions_0.1_0.2 | NPT_I | shell_opt | 4 | 300.0 | 301.30 | right | 300.0 | 301.30 | right | identical |
| fractions_0.1_0.2 | NPT_I | velocity_input | 1 | 300.0 | 301.15 | right | 300.0 | 301.15 | right | identical |
| fractions_0.1_0.2 | NPT_I | velocity_input | 2 | 300.0 | 301.15 | right | 300.0 | 301.15 | right | identical |
| fractions_0.1_0.2 | NPT_I | velocity_input | 4 | 300.0 | 301.15 | right | 300.0 | 301.15 | right | identical |
| fractions_0.1_0.2 | NVE | generated | 1 | 300.0 | 0.08 | WRONG | 300.0 | 298.76 | right | |
| fractions_0.1_0.2 | NVE | generated | 2 | 300.0 | 0.08 | WRONG | 300.0 | 298.76 | right | |
| fractions_0.1_0.2 | NVE | generated | 4 | 300.0 | 0.08 | WRONG | 300.0 | 298.76 | right | |
| fractions_0.1_0.2 | NVE | restart | 1 | 248.0 | 246.37 | right | 248.0 | 246.37 | right | identical |
| fractions_0.1_0.2 | NVE | restart | 2 | 248.0 | 246.37 | right | 248.0 | 246.37 | right | identical |
| fractions_0.1_0.2 | NVE | restart | 4 | 248.0 | 246.37 | right | 248.0 | 246.37 | right | identical |
| fractions_0.1_0.2 | NVE | restart_positions_only | 1 | 300.0 | 0.60 | WRONG | 300.0 | 302.18 | right | |
| fractions_0.1_0.2 | NVE | restart_positions_only | 2 | 300.0 | 0.60 | WRONG | 300.0 | 302.18 | right | |
| fractions_0.1_0.2 | NVE | restart_positions_only | 4 | 300.0 | 0.60 | WRONG | 300.0 | 302.18 | right | |
| fractions_0.1_0.2 | NVE | shell_opt | 1 | 300.0 | 299.23 | right | 300.0 | 299.23 | right | identical |
| fractions_0.1_0.2 | NVE | shell_opt | 2 | 300.0 | 299.23 | right | 300.0 | 299.23 | right | identical |
| fractions_0.1_0.2 | NVE | shell_opt | 4 | 300.0 | 299.23 | right | 300.0 | 299.23 | right | identical |
| fractions_0.1_0.2 | NVE | velocity_input | 1 | 300.0 | 299.66 | right | 300.0 | 299.66 | right | identical |
| fractions_0.1_0.2 | NVE | velocity_input | 2 | 300.0 | 299.66 | right | 300.0 | 299.66 | right | identical |
| fractions_0.1_0.2 | NVE | velocity_input | 4 | 300.0 | 299.66 | right | 300.0 | 299.66 | right | identical |
| fractions_0.1_0.2 | NVE | vibrational | 1 | run failed | | WRONG | 313.6 | 312.44 | right | |
| fractions_0.1_0.2 | NVE | vibrational | 2 | run failed | | WRONG | 313.6 | 312.44 | right | |
| fractions_0.1_0.2 | NVE | vibrational | 4 | run failed | | WRONG | 313.6 | 312.44 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | generated | 1 | 300.0 | 0.08 | WRONG | 300.0 | 300.05 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | generated | 2 | 300.0 | 0.08 | WRONG | 300.0 | 300.05 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | generated | 4 | 300.0 | 0.08 | WRONG | 300.0 | 300.05 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | restart | 1 | 250.5 | 329.96 | WRONG | 250.5 | 329.96 | WRONG | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | restart | 2 | 250.5 | 329.96 | WRONG | 250.5 | 329.96 | WRONG | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | restart | 4 | 250.5 | 329.96 | WRONG | 250.5 | 329.96 | WRONG | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | restart_positions_only | 1 | 300.0 | 0.75 | WRONG | 300.0 | 299.23 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | restart_positions_only | 2 | 300.0 | 0.75 | WRONG | 300.0 | 299.23 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | restart_positions_only | 4 | 300.0 | 0.75 | WRONG | 300.0 | 299.23 | right | |
| fractions_0.1_0.2 | NVE_fixed_atoms | shell_opt | 1 | 300.0 | 299.59 | right | 300.0 | 299.59 | right | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | shell_opt | 2 | 300.0 | 299.59 | right | 300.0 | 299.59 | right | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | shell_opt | 4 | 300.0 | 299.59 | right | 300.0 | 299.59 | right | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | velocity_input | 1 | 304.2 | 304.61 | right | 304.2 | 304.61 | right | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | velocity_input | 2 | 304.2 | 304.61 | right | 304.2 | 304.61 | right | identical |
| fractions_0.1_0.2 | NVE_fixed_atoms | velocity_input | 4 | 304.2 | 304.61 | right | 304.2 | 304.61 | right | identical |
| fractions_0.1_0.2 | NVT | generated | 1 | 300.0 | 300.28 | right | 300.0 | 300.28 | right | |
| fractions_0.1_0.2 | NVT | generated | 2 | 300.0 | 300.28 | right | 300.0 | 300.28 | right | |
| fractions_0.1_0.2 | NVT | generated | 4 | 300.0 | 300.28 | right | 300.0 | 300.28 | right | |
| fractions_0.1_0.2 | NVT | restart | 1 | 248.0 | 248.01 | right | 248.0 | 248.01 | right | identical |
| fractions_0.1_0.2 | NVT | restart | 2 | 248.0 | 248.01 | right | 248.0 | 248.01 | right | identical |
| fractions_0.1_0.2 | NVT | restart | 4 | 248.0 | 248.01 | right | 248.0 | 248.01 | right | identical |
| fractions_0.1_0.2 | NVT | restart_positions_only | 1 | 300.0 | 303.70 | right | 300.0 | 303.70 | right | |
| fractions_0.1_0.2 | NVT | restart_positions_only | 2 | 300.0 | 303.70 | right | 300.0 | 303.70 | right | |
| fractions_0.1_0.2 | NVT | restart_positions_only | 4 | 300.0 | 303.70 | right | 300.0 | 303.70 | right | |
| fractions_0.1_0.2 | NVT | shell_opt | 1 | 300.0 | 300.75 | right | 300.0 | 300.75 | right | identical |
| fractions_0.1_0.2 | NVT | shell_opt | 2 | 300.0 | 300.75 | right | 300.0 | 300.75 | right | identical |
| fractions_0.1_0.2 | NVT | shell_opt | 4 | 300.0 | 300.75 | right | 300.0 | 300.75 | right | identical |
| fractions_0.1_0.2 | NVT | velocity_input | 1 | 300.0 | 301.18 | right | 300.0 | 301.18 | right | identical |
| fractions_0.1_0.2 | NVT | velocity_input | 2 | 300.0 | 301.18 | right | 300.0 | 301.18 | right | identical |
| fractions_0.1_0.2 | NVT | velocity_input | 4 | 300.0 | 301.18 | right | 300.0 | 301.18 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | generated | 1 | 300.0 | 300.28 | right | 300.0 | 300.28 | right | |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | generated | 2 | 300.0 | 300.28 | right | 300.0 | 300.28 | right | |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | generated | 4 | 300.0 | 300.28 | right | 300.0 | 300.28 | right | |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | restart | 1 | 248.0 | 248.01 | right | 248.0 | 248.01 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | restart | 2 | 248.0 | 248.01 | right | 248.0 | 248.01 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | restart | 4 | 248.0 | 248.01 | right | 248.0 | 248.01 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | restart_positions_only | 1 | 300.0 | 303.70 | right | 300.0 | 303.70 | right | |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | restart_positions_only | 2 | 300.0 | 303.70 | right | 300.0 | 303.70 | right | |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | restart_positions_only | 4 | 300.0 | 303.70 | right | 300.0 | 303.70 | right | |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | shell_opt | 1 | 300.0 | 300.75 | right | 300.0 | 300.75 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | shell_opt | 2 | 300.0 | 300.75 | right | 300.0 | 300.75 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | shell_opt | 4 | 300.0 | 300.75 | right | 300.0 | 300.75 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | velocity_input | 1 | 300.0 | 301.18 | right | 300.0 | 301.18 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | velocity_input | 2 | 300.0 | 301.18 | right | 300.0 | 301.18 | right | identical |
| fractions_0.1_0.2 | NVT_and_shell_thermostat | velocity_input | 4 | 300.0 | 301.18 | right | 300.0 | 301.18 | right | identical |

## Without the core-shell model

- argon_nvt: identical
- argon_npt_i: identical
- water_on_carbon_nvt: identical
