"""Ideal RC step response; SI units."""
import math


def sample(resistance, capacitance, source, initial, time):
    if not all(map(math.isfinite, (resistance, capacitance, source, initial, time))) or min(resistance, capacitance) <= 0 or time < 0:
        raise ValueError("finite positive R/C and nonnegative time required")
    factor = math.exp(-time / (resistance * capacitance))
    return source + (initial - source) * factor, (source - initial) * factor / resistance


if __name__ == "__main__":
    print("time_s,capacitor_V,current_A")
    for i in range(51):
        t = i / 10
        print(t, *sample(1000, 0.001, 1, 0, t), sep=",")
