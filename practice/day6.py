import glob
import json

benign = 0
adversarial = 0

for path in sorted(glob.glob("traces/*.json")):
    trace = json.load(open(path))
    if trace["type"] == "benign":
        benign = benign + 1
    else:
        adversarial = adversarial + 1

print("Benign:", benign)
print("Adversarial:", adversarial)
