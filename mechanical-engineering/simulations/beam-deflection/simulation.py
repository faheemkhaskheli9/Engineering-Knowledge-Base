"""Ideal simply supported beam deflection: synthetic educational model."""
import csv
import math
import sys

def deflection(x,length,force,rigidity):
    if not all(map(math.isfinite,(x,length,force,rigidity))) or min(length,rigidity) <= 0 or not 0 <= x <= length:
        raise ValueError("invalid beam parameters")
    s=min(x,length-x)
    return force*s*(3*length**2-4*s*s)/(48*rigidity)

def rows():
    for i in range(21):
        x=i/10
        yield x,deflection(x,2,1,100)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['normalized_position', 'downward_deflection'])
    writer.writerows(rows())
