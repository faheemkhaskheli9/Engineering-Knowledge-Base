"""Analytic inert tracer wash-in/wash-out toy model."""
import math


def concentration(initial,inlet,volume,flow,time):
    if not all(map(math.isfinite,(initial,inlet,volume,flow,time))) or min(initial,inlet,flow,time)<0 or volume<=0:
        raise ValueError("finite nonnegative concentrations, flow and time; positive volume")
    fraction=-math.expm1(-(flow*time)/volume)
    return (1-fraction)*initial+fraction*inlet


if __name__=="__main__":
    print("time,concentration_arbitrary")
    for t in range(21):
        print(t,concentration(0,1,1,.2,t),sep=",")
