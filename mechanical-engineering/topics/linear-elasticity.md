# Axial stress, strain and linear elasticity

Status: draft
Tags: engineering stress; strain; Young modulus; displacement; elastic energy

## Concepts

For an ideal uniform rod under axial tensile or compressive force F, engineering stress σ=F/A₀, engineering strain ε=ΔL/L₀, and within the linear elastic region σ=Eε. Under an ideal quasi-static load the elastic energy is ½FΔL.

## Worked example

With synthetic L₀=1 m, A₀=0.001 m², E=10⁹ Pa and F=1000 N, the model predicts σ=10⁶ Pa, strain 0.001, elongation 0.001 m, and energy 0.5 J.

## Limitations and safety

Uniform small-strain linear model; no yielding, buckling, fatigue, geometry changes, defects or material verification. The model rejects |strain|>0.01 as a demonstration-domain limit, not a safe design threshold. Not structural design guidance.

## Simulation

Run [simulation.py](../simulations/linear-elasticity/simulation.py) with Python 3.10+; standard-library-only standalone educational CSV. [Tests](../simulations/linear-elasticity/test_simulation.py) check key properties. New independent educational demonstration.

## Further reading

- [OpenStax University Physics Vol. 1 §12.3](https://openstax.org/books/university-physics-volume-1/pages/12-3-stress-strain-and-elastic-modulus) — fundamental model or concept; checked 2026-12-30. Original teaching example; independent review pending.
