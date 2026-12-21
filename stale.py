import json
import sys

values = json.load(sys.stdin)
json.dump(min(values, default=None), sys.stdout)
