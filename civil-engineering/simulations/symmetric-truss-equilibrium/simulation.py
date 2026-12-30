"""Ideal symmetric triangular truss equilibrium: synthetic educational model."""
import csv
import math
import sys

def forces(p,theta):
    if not all(map(math.isfinite,(p,theta))) or p < 0 or not .1 <= theta <= math.pi/2-.1:
        raise ValueError("invalid normalized diagram")
    return -p/(2*math.sin(theta)), p/(2*math.tan(theta)),p/2

def rows():
    for degrees in (30,45,60):
        yield degrees,*forces(1,math.radians(degrees))


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['angle_deg', 'upper_member_tension_sign', 'lower_tie_tension', 'support_reaction'])
    writer.writerows(rows())
