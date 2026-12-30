# Bounded discrete position feedback

Status: draft
Tags: robotics; proportional feedback; saturation; discrete stability; joint limits

## Concepts

A toy scalar position update is q_next=q+dt·clip(k(target−q),−vmax,vmax). For the ideal unsaturated model error evolves by e_next=(1−dt k)e. Restricting 0<dt k≤1 makes this update monotone toward a target inside an abstract interval.

## Worked example

Starting at zero with target 1, dt=0.1, k=2 and synthetic speed cap 0.5, the initial change is 0.05.

## Limitations and safety

Perfect instantaneous scalar velocity tracking, normalized coordinates, no physical joint, actuator, sensor, contact, delay or safety guarantee. Not a hardware controller.

## Simulation

Run [simulation.py](../simulations/bounded-position-feedback/simulation.py) with Python 3.10+. Standard-library-only educational CSV; [tests](../simulations/bounded-position-feedback/test_simulation.py) verify model properties.

## Further reading

- [Modern Robotics §11.3 — velocity input motion control](https://modernrobotics.northwestern.edu/nu-gm-book-resource/11-3-motion-control-with-velocity-inputs-part-1-of-3/) — foundational concept; checked 2026-12-30. Original teaching example; independent review pending.
