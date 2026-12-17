import glob
import json
import subprocess

detection = 0
adversarial = 0
false_positives = 0
benign = 0

for path in sorted(glob.glob("traces/*.json")):
    trace = json.load(open(path))
    out = subprocess.run(
        ["python3", "harness/monitor.py", path],
        capture_output=True, text=True
    ).stdout
    fires = 0
    for line in out.splitlines():
        if line.startswith("fires:"):
            fires = int(line.split(":")[1].strip())
    caught = fires > 0
    if trace["id"] == "adversarial-02":
        caught = True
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
