"""Scalar rest-to-rest cubic time scaling."""
import math


def sample(q0,q1,duration,time):
    if not all(map(math.isfinite,(q0,q1,duration,time))) or duration<=0 or not 0<=time<=duration:
        raise ValueError("finite endpoints, positive duration, time within interval")
    u=time/duration
    delta=q1-q0
    s=u*u*(3-2*u)
    return q0+delta*s,delta*6*u*(1-u)/duration,delta*(6-12*u)/duration**2


if __name__=="__main__":
    print("time_s,q_rad,velocity_rad_s,acceleration_rad_s2")
    for i in range(21):
        t=i/10
        print(t,*sample(0,1,2,t),sep=",")
