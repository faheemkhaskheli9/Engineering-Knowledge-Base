"""Bounded discrete position feedback: synthetic educational model."""
import csv
import math
import sys

def step(q,target,dt,k,vmax,lower,upper):
    if not all(map(math.isfinite,(q,target,dt,k,vmax,lower,upper))) or not lower <= q <= upper or not lower <= target <= upper or min(dt,k,vmax) <= 0 or dt*k > 1:
        raise ValueError("invalid monotone model inputs")
    v=max(-vmax,min(vmax,k*(target-q)))
    return max(lower,min(upper,q+dt*v))

def rows():
    q=0
    for i in range(41):
        yield i,q,1-q
        q=step(q,1,.1,2,.5,0,1)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['step', 'position', 'error'])
    writer.writerows(rows())
