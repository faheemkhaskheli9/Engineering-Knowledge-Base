# Planar two-link robot kinematics

Status: draft
Tags: forward kinematics; inverse kinematics; workspace; singularity

## Concepts

For a planar arm with two revolute joints, endpoint coordinates are x=L₁ cos θ₁+L₂ cos(θ₁+θ₂), y=L₁ sin θ₁+L₂ sin(θ₁+θ₂). Inverse kinematics uses cos θ₂=(x²+y²−L₁²−L₂²)/(2L₁L₂), then θ₁=atan2(y,x)−atan2(L₂ sin θ₂,L₁+L₂ cos θ₂). Most reachable points admit two branches; reach is bounded by |L₁−L₂| and L₁+L₂. At a fully folded equal-link origin, infinitely many solutions exist.

## Worked example

For L₁=L₂=1 m and target (1,1) m, (θ₁,θ₂)=(0,π/2) and (π/2,−π/2) both reach the target.

## Limitations and safety

Pure geometric 2D model; ignores joint limits, collision, dynamics, motor behavior and uncertainty. Origin degeneracy returns one representative solution. Not for controlling physical machinery. Inverse solver supports link-length ratios of at least 10⁻¹²; extremely unequal lengths require higher-precision arithmetic.

## Simulation

Run [simulation.py](../simulations/planar-arm-kinematics/simulation.py) with Python 3.10+; it outputs synthetic CSV with no external dependencies. [Tests](../simulations/planar-arm-kinematics/test_simulation.py) check the key properties. This is an independent standalone model.

## Further reading

- [University of Illinois ECE 470, lecture 11](https://publish.illinois.edu/ece470-intro-robotics/files/2024/02/ECE470Lec11-2.pdf#page=4) — foundational concept; checked 2026-12-30. Original educational model and example, not independently reviewed.
