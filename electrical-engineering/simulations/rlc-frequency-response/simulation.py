"""Series RLC frequency response. Synthetic educational model."""
import csv
import sys
import math

def impedance(r,l,c,omega):
    if not all(map(math.isfinite, (r,l,c,omega))) or min(r,l,c,omega) <= 0:
        raise ValueError("all inputs must be positive")
    return math.hypot(r, omega*l-1/(omega*c))

def rows():
    for omega in (.25,.5,1,2,4):
        z = impedance(1,1,1,omega)
        yield omega,z,1/z


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["normalized_angular_frequency","impedance","unit_voltage_current"])
    writer.writerows(rows())
