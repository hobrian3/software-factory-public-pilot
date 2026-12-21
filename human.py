import json
import sys

numbers = json.load(sys.stdin)
if not isinstance(numbers, list) or any(type(n) is not int for n in numbers):
    raise ValueError("Expected a JSON array of integers")
json.dump(sum(n % 2 == 0 for n in numbers), sys.stdout)
