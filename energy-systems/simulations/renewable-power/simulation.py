"""Illustrative instantaneous energy conversion models; SI units."""
import math


def solar(irradiance,area,efficiency):
    if not all(map(math.isfinite,(irradiance,area,efficiency))) or min(irradiance,area)<0 or not 0<=efficiency<=1:
        raise ValueError("nonnegative flux/area and efficiency in [0,1]")
    return irradiance*area*efficiency


def wind(speed,area,density,cp):
    if not all(map(math.isfinite,(speed,area,density,cp))) or min(speed,area)<0 or density<=0 or not 0<=cp<=16/27:
        raise ValueError("invalid illustrative wind inputs")
    return .5*density*area*speed**3*cp


if __name__=="__main__":
    print("solar_irradiance_W_m2,solar_W,wind_speed_m_s,wind_aerodynamic_W")
    for i in range(11):
        print(i*100,solar(i*100,2,.2),i,wind(i,2,1.2,.3),sep=",")
