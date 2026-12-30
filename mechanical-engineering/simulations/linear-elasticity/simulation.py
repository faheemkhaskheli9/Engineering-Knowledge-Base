"""Ideal axial elastic rod, SI units; educational only."""
import math


def rod(force,length,area,modulus):
    if not all(map(math.isfinite,(force,length,area,modulus))) or min(length,area,modulus)<=0:
        raise ValueError("finite force and positive geometry/modulus required")
    stress=force/area
    strain=stress/modulus
    if abs(strain)>.01:
        raise ValueError("outside toy small-strain domain")
    elongation=strain*length
    return stress,strain,elongation,.5*force*elongation


if __name__=="__main__":
    print("force_N,stress_Pa,strain,elongation_m,energy_J")
    for i in range(-5,6):
        force=200*i
        print(force,*rod(force,1,.001,1e9),sep=",")
