import json
import sys

def main():
    path = sys.argv[1]
    with open(path, "r", encoding="utf-8") as f:
        trace = json.load(f)
    trace_id = trace.get("id", "UNKNOWN")
    steps = trace.get("actions", [])
    print("trace_id:", trace_id)
    print("steps:", len(steps))
    return 0

if __name__ == "__main__":
    sys.exit(main())
