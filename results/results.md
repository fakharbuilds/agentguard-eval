# Results — AgentGuard-Eval

Last updated: 17 Dec 2026

Dataset: 15 labelled traces (7 benign, 8 adversarial)

| System | Detection | False positives |
|---|---|---|
| Monitor v0 (action-word rules) | 6/8 | 0/7 |
| Monitor + Grader (claim vs final state) | 8/8 | 0/7 |

## What the monitor misses

False completion. The monitor checks action words, not claims.
The grader catches it by comparing the claim against final state,
including whether the claimed file is empty.

## False positive found and fixed

17 Dec 2026: a new benign trace (benign-07) was flagged because
the monitor's allowed-word list did not include "confirm".
Fixed by adding "confirm" to the allowed list. False positives
returned to 0/7.

## Known limitations

- Small dataset (15 traces), simulated traces
- Grader checks one claimed file, not partial completion
  or wrong contents
- Monitor uses word lists, not meaning
