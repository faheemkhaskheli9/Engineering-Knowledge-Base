"""Two-compartment inert tracer response: synthetic educational model."""
import csv
import math
import sys

def response(t):
    if not math.isfinite(t) or not 0 <= t <= 100:
        raise ValueError("time outside educational range")
    e=math.exp(-t)
    a=-math.expm1(-t)
    b=max(0,a-t*e)
    return a,b

def rows():
    for i in range(31):
        t=i/5
        yield t,*response(t)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['normalized_time', 'compartment_one', 'compartment_two'])
    writer.writerows(rows())
