# Ideal simply supported beam shear and bending moment

Status: draft
Tags: statics; shear force; bending moment; support reaction

## Concepts

For a massless ideal simply supported beam of span L and a centered downward point load P, equilibrium gives support reactions P/2 each. With positive sagging moment, M(x)=P x/2 for x≤L/2 and P(L−x)/2 above that point; shear jumps from +P/2 to −P/2 at the point load. At the load position this code returns the right-hand limit; at span endpoints it returns the internal value.

## Worked example

A hypothetical L=2 m, P=100 N beam has maximum moment 50 N·m in this ideal statics exercise.

## Limitations and safety

Idealized reactions and internal forces only; no real construction, strength, deflection, stability, load combinations, material properties, standards or safety approval. No structural design guidance.

## Simulation

Run [simulation.py](../simulations/simply-supported-beam/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/simply-supported-beam/test_simulation.py) check model properties. New independent educational demonstration.

## Further reading

- [Engineering Statics §8.4](https://engineeringstatics.org/VM_diagrams.html) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
