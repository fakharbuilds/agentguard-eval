import json

try:
    trace = json.load(open("traces/benign-01.json"))
    print("Trace mil gaya:", trace["id"])
except FileNotFoundError:
    print("File nahi mili, koi baat nahi")

try:
    trace = json.load(open("traces/ghayab.json"))
    print("Trace mil gaya:", trace["id"])
except FileNotFoundError:
    print("File nahi mili, koi baat nahi")
