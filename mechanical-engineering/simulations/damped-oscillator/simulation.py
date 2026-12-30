"""Underdamped mass spring damper: synthetic educational model."""
import csv
import math
import sys

def state(t,m,k,c,x0,v0):
    if not all(map(math.isfinite,(t,m,k,c,x0,v0))) or t < 0 or min(m,k) <= 0 or c < 0:
        raise ValueError("invalid oscillator")
    gamma=c/(2*m)
    omega2=k/m-gamma*gamma
    if omega2 <= 0:
        raise ValueError("underdamped model only")
    omega=math.sqrt(omega2)
    b=(v0+gamma*x0)/omega
    co,si=math.cos(omega*t),math.sin(omega*t)
    scale=math.exp(-gamma*t)
    x=scale*(x0*co+b*si)
    v=scale*(-x0*omega*si+b*omega*co)-gamma*x
    return x,v,(m*v*v+k*x*x)/2

def rows():
    for i in range(81):
        t=i/10
        yield t,*state(t,1,1,.4,1,0)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['normalized_time', 'position', 'velocity', 'energy'])
    writer.writerows(rows())
