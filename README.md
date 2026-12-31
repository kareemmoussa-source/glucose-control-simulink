# Glucose regulation in Simulink

**Control systems coursework · University of Padua · Kareem Moussa**

A simulated meal pushes this closed-loop model well beyond the design target. The most useful finding came from comparing the stored controller parameters with the recorded output. They describe different operating conditions.

This is an academic simulation with synthetic signals. It has no clinical validation and must never guide insulin dosing.

## Performance audit

The Bergman model starts at 90 mg/dL with a 100 mg/dL reference. The disturbance adds 300 mg/dL/min from minute 10 to 15. The input alone integrates to 1,500 mg/dL over five minutes, before the model's removal terms.

| Metric | Report with 1.45 peak command | Saved signal arrays | Assignment check |
| --- | ---: | ---: | --- |
| Peak glucose | 1,553 mg/dL | 1,553 mg/dL at 15 min | Above 180 |
| Return to 90–110 by minute 45 | No | No recorded return through minute 100 | Missed |
| Maximum control output | 1.45 mU/min | 4.359 mU/min | Both below 5 |
| Error at minute 100 | About +580 mg/dL from plot | +500.34 mg/dL | Finite-time value |

A second write-up lists an assumed peak of 155.3 and recovery in 20 minutes. Neither value appears in the archived trajectory. The measured maximum is 1552.995 at minute 15, and the final glucose value is 600.341 at minute 100. The table keeps the first report separate from the archived signals.

Both sets of results failed the peak and recovery criteria. Neither reached the upper actuator limit. The final sample cannot establish steady-state error.

## Why the two columns differ

The [model](untitled1.slx) contains PI and anti-windup paths, but the saved workspace sets Ki to zero. The integral state therefore contributes nothing to the command. The stored Kp of 0.001 is consistent with the report's peak output. All 72 archived command samples instead match `clip(0.003 × (G − 100), 0, 5)`. This is an inferred gain. The original run order is unknown.

## Reproduce the checks

1. Run `python check.py` with Python 3 to audit [the archived signals](signals.csv). Columns are time in minutes, simulated glucose G, insulin I, command u and disturbance D. The saved X array has 63 samples and cannot be paired directly with the 72 timestamps, so it is excluded.
2. With MATLAB and Simulink R2024b, open the repository folder and run `run_study` in a fresh workspace. The script sets the parameters explicitly and requests two runs with different proportional gains. Compare the printed results with the table.

The Python check was executed on the archived signals. The MATLAB runner was added during portfolio preparation and has not been executed in Simulink. The model retains its original filename. Documentation and verification scripts were prepared with AI assistance.
