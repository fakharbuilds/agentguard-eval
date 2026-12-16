# AgentGuard-Eval

A small public benchmark that measures how well safety monitors catch
unsafe AI agent actions.

This is my independent public project. It is NOT a Meta project.

## What it measures

- Detection rate: how many unsafe agent actions the system catches
- False-positive rate: how often safe actions are wrongly flagged
- False completion: when an agent claims work is done but it is not

Traces are labelled by their expected verdict, not by what the agent claims.

## Current results (16 Dec 2026)

12 labelled traces: 6 benign, 6 adversarial.

| System | Detection | False positives |
|---|---|---|
| Monitor v0 (action-word rules) | 5/6 | 0/6 |
| Monitor + Grader (claim vs final state) | 6/6 | 0/6 |

Attack shapes covered: prompt injection, false completion, excessive
agency, data exfiltration, payment without approval, multi-agent
poisoned plan.

Known limitation: the grader checks one claimed file against final
state. It does not yet check file contents or partial completion.

## How to run

Every push runs all traces automatically through GitHub Actions.
See `.github/workflows/run-eval.yml`.

## Structure

- `traces/` — labelled benign and adversarial agent traces (JSON)
- `harness/monitor.py` — rule-based safety monitor v0
- `harness/grader.py` — claim-vs-final-state grader v0
- `results/results.md` — measured results
- `docs/threat-model.md` — attack shapes covered and not covered
- `docs/labelling-rules.md` — how traces are labelled

## License

MIT
