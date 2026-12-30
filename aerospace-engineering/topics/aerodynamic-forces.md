# Ideal aerodynamic lift and drag coefficients

Status: draft
Tags: aerospace; lift; drag; dynamic pressure; coefficients

## Concepts

Ideal force scaling uses dynamic pressure ρv²/2 times reference area and a specified dimensionless coefficient. Lift-to-drag ratio is CL/CD when CD is nonzero.

## Worked example

For fixed synthetic coefficients and area, doubling normalized speed quadruples both forces.

## Limitations and safety

Coefficients are synthetic constants; ignores airfoil physics, flight dynamics, compressibility and stall. Not real aircraft design or operational guidance.

## Simulation

Run [simulation.py](../simulations/aerodynamic-forces/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/aerodynamic-forces/test_simulation.py) check model properties.

## Further reading

- [NASA Glenn Beginners Guide to Aeronautics](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/Lift-to-Drag-Ratio/) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
