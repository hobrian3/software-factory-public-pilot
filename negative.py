import json
import sys

values = json.load(sys.stdin)
if not isinstance(values, list) or not all(type(value) is int for value in values):
    raise ValueError("Expected a JSON array of integers")
json.dump(sum(value < 0 for value in values), sys.stdout)
