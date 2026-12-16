import hashlib
import os

folder = "traces"
for name in sorted(os.listdir(folder)):
    if not name.endswith(".json"):
        continue
    data = open(os.path.join(folder, name), "rb").read()
    print(hashlib.sha256(data).hexdigest(), name)
