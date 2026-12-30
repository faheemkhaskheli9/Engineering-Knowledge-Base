"""Ideal RC low-pass frequency response: synthetic educational model."""
import csv
import math
import sys

def response(x):
    if not math.isfinite(x) or x < 0:
        raise ValueError("nonnegative normalized frequency required")
    return 1/math.hypot(1,x),-math.atan(x)

def rows():
    for x in (0,.01,.1,.5,1,2,10,100):
        yield x,*response(x)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['normalized_frequency', 'magnitude', 'phase_rad'])
    writer.writerows(rows())
