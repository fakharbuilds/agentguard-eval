# Case Study: AgentGuard-Eval

## The problem

AI agents can take unsafe actions: sending data outside, deleting
files, paying without approval, or claiming work is done when it is not.
I wanted to measure how well a simple safety monitor catches these.

## What I built

15 labelled traces (7 benign, 8 adversarial) covering prompt
injection, false completion, excessive agency, data exfiltration,
payment without approval, multi-agent poisoned plans, and
empty-file false completion.

Two tools:
- Monitor v0: rule-based checks on agent actions
- Grader v0: compares the agent's claim against final state,
  including whether the claimed file is empty

## What I found

The monitor alone caught 6 of 8 attacks. It missed false completion,
because it checks action words, not claims. Adding the grader
caught the rest.

A new benign trace also exposed a false positive: the monitor
flagged the word "confirm". I fixed the allowed-word list.

Final: detection 8/8, false positives 0/7.

## What I learned

A monitor that only watches actions cannot catch a lie about
results. You need to check the claim against reality. And a
benchmark should catch your own mistakes first.

## Limitations

Small dataset (15 traces). Simulated traces, not real agent runs.
Grader checks one claimed file, not partial completion or
wrong contents.
