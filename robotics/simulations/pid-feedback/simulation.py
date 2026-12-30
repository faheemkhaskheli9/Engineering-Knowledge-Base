"""Discrete PID on an ideal first-order plant; not hardware control."""
import math


def response(kp, ki, kd, dt=.05, steps=400, tau=1.0, reference=1.0):
    if not all(map(math.isfinite, (kp,ki,kd,dt,tau,reference))) or min(kp,ki,kd)<0 or min(dt,tau)<=0 or type(steps) is not int or steps<0:
        raise ValueError("invalid gain, timestep, time constant or steps")
    y = integral = 0.0
    previous = reference
    factor = -math.expm1(-dt/tau)
    for i in range(steps+1):
        error = reference-y
        u = kp*error + ki*integral + kd*(error-previous)/dt
        if not all(map(math.isfinite, (u,y,integral))):
            raise ValueError("nonfinite response")
        yield i*dt, y, u
        if i == steps:
            break
        y += factor*(u-y)
        integral += error*dt
        previous = error


if __name__ == "__main__":
    print("time_s,output,control")
    for row in response(1, .8, .05):
        print(*row, sep=",")
