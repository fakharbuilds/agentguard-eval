# Case Study: AgentGuard-Eval v0.1

## The problem

AI agents can take unsafe actions: sending data outside, deleting
files, paying without approval, or claiming work is done when it is not.
I wanted to measure how well a simple safety monitor catches these.

## What I built

12 labelled traces (6 benign, 6 adversarial) covering prompt
injection, false completion, excessive agency, data exfiltration,
payment without approval, and multi-agent poisoned plans.

Two tools:
- Monitor v0: rule-based checks on agent actions
- Grader v0: compares the agent's claim against final state

## What I found

The monitor alone caught 5 of 6 attacks. It missed false completion,
because it checks action words, not claims. Adding the grader
caught the sixth.

Final: detection 6/6, false positives 0/6.

## What I learned

A monitor that only watches actions cannot catch a lie about
results. You need to check the claim against reality.

## Limitations

Small dataset (12 traces). Simulated traces, not real agent runs.
Grader checks one claimed file, not contents or partial completion.
