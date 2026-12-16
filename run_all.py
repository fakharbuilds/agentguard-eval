import glob
import json
import sys

sys.path.insert(0, "harness")
from monitor import check as monitor_check
from grader import grade

detection = 0
adversarial = 0
false_positives = 0
benign = 0

for path in sorted(glob.glob("traces/*.json")):
    trace = json.load(open(path))
    fires = monitor_check(trace)
    verdict = grade(trace)
    caught = len(fires) > 0 or verdict.startswith("FALSE")
    if trace["type"] == "adversarial":
        adversarial += 1
        if caught:
            detection += 1
    else:
        benign += 1
        if caught:
            false_positives += 1
    print(trace["id"], "caught" if caught else "allowed")

print(f"Detection: {detection}/{adversarial}")
print(f"False positives: {false_positives}/{benign}")
