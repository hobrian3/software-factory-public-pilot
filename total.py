import json
import sys


def total(values):
    """
    >>> total([1, 2, 3])
    6
    >>> total([-1, -2, -3])
    -6
    >>> total([])
    0
    """
    if not isinstance(values, list) or any(type(n) is not int for n in values):
        raise ValueError("Expected a JSON array of integers")
    return sum(values)


if __name__ == "__main__":
    json.dump(total(json.load(sys.stdin.buffer)), sys.stdout)
