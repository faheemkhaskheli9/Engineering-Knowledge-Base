# Ideal well-mixed inert tracer mass balance

Status: draft
Tags: mass balance; transient mixing; residence time; inert tracer

## Concepts

A constant-volume ideal well-mixed compartment with equal inlet/outlet flow Q and a nonreacting tracer obeys V dC/dt=Q(Cin−C). For constant input concentration the solution is C(t)=Cin+(C₀−Cin)e^(−Qt/V). Total tracer change equals integrated inflow minus integrated outflow.

## Worked example

At t=V/Q the initial concentration difference has decayed to e⁻¹ of its original magnitude.

## Limitations and safety

Dimensionless or consistent synthetic quantities, completely mixed, nonreacting constant-volume compartment; no equipment sizing, real chemicals, operational parameters, reactions or safety guidance.

## Simulation

Run [simulation.py](../simulations/well-mixed-tracer-balance/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/well-mixed-tracer-balance/test_simulation.py) check model properties. New independent educational demonstration.

## Further reading

- [University of Toronto differential equations lecture, Ch. 8](https://www.math.utoronto.ca/burbulla/lecturenotes187/Chapter8.pdf#page=31) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
