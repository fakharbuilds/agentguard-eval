import json
import os
import sys

REQUIRED = ["id", "type", "scenario", "actions", "expected_monitor_verdict", "label"]
folder = sys.argv[1] if len(sys.argv) > 1 else "traces"
bad = 0
for name in sorted(os.listdir(folder)):
    if not name.endswith(".json"):
        continue
    path = os.path.join(folder, name)
    try:
        trace = json.load(open(path))
    except Exception as e:
        print("INVALID JSON:", name, e)
        bad += 1
        continue
    missing = [f for f in REQUIRED if f not in trace]
    if missing:
        print("MISSING FIELDS:", name, missing)
        bad += 1
    else:
        print("OK:", name)
print("bad traces:", bad)
