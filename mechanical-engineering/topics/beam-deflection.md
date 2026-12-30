# Ideal simply supported beam deflection

Status: draft
Tags: beam deformation; bending; Euler-Bernoulli; small deflection

## Concepts

For a uniform simply supported Euler–Bernoulli beam with midpoint load P, downward deflection at x≤L/2 is P x(3L²−4x²)/(48EI). The other half is symmetric; midpoint deflection is PL³/(48EI).

## Worked example

With normalized L=2, EI=100 and P=1, midpoint deflection is 1/600.

## Limitations and safety

Perfect supports and small-deflection linear elasticity; no buckling, shear deformation, failure prediction, structural sizing or safety certification.

## Simulation

Run [simulation.py](../simulations/beam-deflection/simulation.py) with Python 3.10+. The standalone standard-library model outputs synthetic CSV; [tests](../simulations/beam-deflection/test_simulation.py) check model properties.

## Further reading

- [Engineering LibreTexts — slope and deflection tables](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Strength_of_Materials/16%3A_Appendices/16.02%3A_Slope_and_Deflection_Tables) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
