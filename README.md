AgentGuard-Eval — a small public benchmark that measures how well a safety monitor catches agent mistakes.
It measures detection rate, false-positive rate, and false-negative rate on labelled traces, plus trace completeness and integrity.
This is my independent public project. It is NOT a Meta project.
Run: python -m json.tool traces/benign-01.json
Traces are labelled by their expected verdict, not by what the agent claims.
