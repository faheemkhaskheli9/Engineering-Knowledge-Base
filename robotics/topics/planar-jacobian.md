# Planar arm Jacobian and differential kinematics

Status: draft
Tags: Jacobian; velocity; singularity; differential kinematics

## Concepts

Differentiating planar 2R forward kinematics yields J, mapping joint angular rates to tip velocity v=J q̇. Entries are J₁₁=−L₁sin q₁−L₂sin(q₁+q₂), J₁₂=−L₂sin(q₁+q₂), J₂₁=L₁cos q₁+L₂cos(q₁+q₂), J₂₂=L₂cos(q₁+q₂). Determinant L₁L₂sin q₂ vanishes when links are collinear.

## Worked example

With lengths 1 m, q₁=0, q₂=π/2 and joint rates (1,0) rad/s, the tip velocity is (−1,1) m/s. At q₂=0 the two-column Jacobian loses rank.

## Limitations and safety

Local differential model only; no joint limits, dynamics, obstacles or controller. Near singularity inversion can require unrealistically large joint rates. No hardware commands.

## Simulation

Run [simulation.py](../simulations/planar-jacobian/simulation.py) with Python 3.10+; standalone, standard-library-only synthetic CSV. [Tests](../simulations/planar-jacobian/test_simulation.py) check model properties. This is a new independent numerical or geometric demonstration.

## Further reading

- [Modern Robotics, Velocity Kinematics and Statics](https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/) — foundational reference; checked 2026-12-30. Original teaching model; independent review pending.
