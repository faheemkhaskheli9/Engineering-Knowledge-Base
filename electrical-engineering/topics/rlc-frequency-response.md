# Series RLC frequency response

Status: draft
Tags: RLC; resonance; impedance; reactance; AC

## Concepts

A series ideal RLC circuit has impedance magnitude sqrt(R²+(ωL−1/(ωC))²). At ω₀=1/sqrt(LC), reactive terms cancel and impedance equals R.

## Worked example

With normalized R=L=C=1, resonance occurs at angular frequency 1 and impedance is 1.

## Limitations and safety

Ideal linear components and steady sinusoidal source; no hardware sizing, safety-critical applications or mains wiring.

## Simulation

Run [simulation.py](../simulations/rlc-frequency-response/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/rlc-frequency-response/test_simulation.py) check model properties.

## Further reading

- [OpenStax University Physics Vol. 2 §15.3](https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
