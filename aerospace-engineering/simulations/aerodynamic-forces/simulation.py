"""Ideal aerodynamic lift and drag coefficients. Synthetic educational model."""
import csv
import sys
import math

def forces(speed, density, area, cl, cd):
    if not all(map(math.isfinite, (speed,density,area,cl,cd))) or speed < 0 or min(density,area) <= 0 or cd < 0:
        raise ValueError("invalid ideal inputs")
    q = density*speed**2/2
    return q*area*cl, q*area*cd

def rows():
    for speed in (0,1,2,3,4):
        yield speed, *forces(speed,1,1,.5,.1)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["normalized_speed","lift","drag"])
    writer.writerows(rows())
