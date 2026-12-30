# Ideal symmetric triangular truss equilibrium

Status: draft
Tags: statics; plane truss; method of joints; axial forces

## Concepts

Three ideal pin-jointed members form a triangle with symmetric upper joint and lower tie. For a downward abstract load P and two equal inclinations θ, each upper member has signed tensile force −P/(2 sin θ), and tie force equals P/(2 tan θ). Support reactions are P/2.

## Worked example

For P=1 and θ=45° in normalized units, upper member force is −√2/2 and lower tie force is 0.5.

## Limitations and safety

Only an equilibrium diagram with ideal massless members, no material strength, buckling, loads in service, structural sizing or safety certification.

## Simulation

Run [simulation.py](../simulations/symmetric-truss-equilibrium/simulation.py) with Python 3.10+. Standard-library-only educational CSV; [tests](../simulations/symmetric-truss-equilibrium/test_simulation.py) verify model properties.

## Further reading

- [Engineering LibreTexts — method of joints](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_Map_%28Moore_et_al.%29/05%3A_Engineering_Structures/5.04%3A_Method_of_Joints) — foundational concept; checked 2026-12-30. Original teaching example; independent review pending.
