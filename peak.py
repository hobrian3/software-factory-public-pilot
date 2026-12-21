#!/usr/bin/env python3
import json
import sys

values = json.load(sys.stdin)
if not isinstance(values, list) or not all(type(value) is int for value in values):
    raise ValueError("Expected a JSON array of integers")
json.dump(max(values, default=None), sys.stdout)
