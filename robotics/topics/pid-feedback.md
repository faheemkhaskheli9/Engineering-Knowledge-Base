# PID feedback control

Status: draft
Tags: PID; feedback; setpoint; first-order plant

## Concepts

A PID controller forms u=Kp e+Ki∫e dt+Kd de/dt, where e=reference−output. Proportional feedback responds immediately, integral action can remove steady-state error in a stable loop, and derivative action responds to changing error. Here the plant y′=(u−y)/τ has an exact zero-order-hold discrete update; the controller is sampled.

## Worked example

For the dimensionless first-order plant τ=1 and unit reference, Kp=1 alone settles at 0.5. A suitable positive integral gain can move the steady-state output toward 1.

## Limitations and safety

No actuator limits, noise, delays, nonlinearities, or safety interlocks. Gains are educational choices for this toy plant; arbitrary tuning can be unstable. Not a hardware controller.

## Simulation

Run [simulation.py](../simulations/pid-feedback/simulation.py) with Python 3.10+; standalone, standard-library-only synthetic CSV. [Tests](../simulations/pid-feedback/test_simulation.py) check model properties. This is a new independent numerical or geometric demonstration.

## Further reading

- [University of Michigan CTMS PID tutorial](https://ctms.engin.umich.edu/CTMS/index.php?example=Introduction&section=ControlPID) — foundational reference; checked 2026-12-30. Original teaching model; independent review pending.
