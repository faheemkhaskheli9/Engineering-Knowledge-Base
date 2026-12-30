# Rest-to-rest cubic trajectory time scaling

Status: draft
Tags: motion planning; time scaling; cubic polynomial; velocity acceleration

## Concepts

A scalar joint coordinate from q₀ to q₁ over duration T can follow q=q₀+(q₁−q₀)s, where s=3u²−2u³ and u=t/T. The time scaling has zero endpoint velocity, with ṡ=(6u−6u²)/T and s̈=(6−12u)/T². Acceleration generally jumps at the endpoints when concatenated with stationary segments.

## Worked example

For q₀=0, q₁=1 rad, T=2 s, at t=1 s position is 0.5 rad and velocity is 0.75 rad/s.

## Limitations and safety

Single unconstrained geometric trajectory, no joint, collision, torque, velocity or jerk feasibility checks. Not a hardware motion command or safe controller.

## Simulation

Run [simulation.py](../simulations/cubic-trajectory/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/cubic-trajectory/test_simulation.py) check model properties. New independent educational demonstration.

## Further reading

- [Modern Robotics §9.1–9.2](https://modernrobotics.northwestern.edu/nu-gm-book-resource/9-1-and-9-2-point-to-point-trajectories-part-2-of-2/) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
