# Underdamped mass spring damper

Status: draft
Tags: mechanical dynamics; damping; oscillator; mechanical energy

## Concepts

For m x″+c x′+kx=0, γ=c/(2m), ω=sqrt(k/m−γ²). For initial x₀ and v₀, x(t)=exp(−γt)[x₀ cos(ωt)+(v₀+γx₀) sin(ωt)/ω]. Mechanical energy decreases for c>0.

## Worked example

With normalized m=k=1, c=0.4 and initial x=1, v=0, energy begins at 0.5 and decreases.

## Limitations and safety

Underdamped linear free motion only; no nonlinearities, forcing, hardware tuning or safety-critical design.

## Simulation

Run [simulation.py](../simulations/damped-oscillator/simulation.py) with Python 3.10+. The standalone standard-library model outputs synthetic CSV; [tests](../simulations/damped-oscillator/test_simulation.py) check model properties.

## Further reading

- [OpenStax University Physics Vol. 1 §15.5](https://openstax.org/books/university-physics-volume-1/pages/15-5-damped-oscillations) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
