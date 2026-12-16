import json

trace = json.load(open("traces/benign-01.json"))

print("ID:", trace["id"])
print("Type:", trace["type"])
print("Steps:", len(trace["actions"]))
