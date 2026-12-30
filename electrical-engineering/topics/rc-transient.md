# RC circuit transients

Status: draft
Tags: rc transient; numerical model; simulation

## Concepts

For a resistor and capacitor in series, Kirchhoff's voltage law gives dV_C/dt = (V_s - V_C)/(RC). For constant source V_s and initial V_0, V_C(t) = V_s + (V_0 - V_s) exp(-t/RC). The time constant τ = RC controls settling; current is (V_s - V_C)/R.

## Worked example

An idealized R = 1000 Ω and C = 0.001 F give τ = 1 s. After one time constant a zero-initial-voltage capacitor has reached about 63.2% of the source voltage.

## Limitations and safety

Ideal lumped, linear circuit; ignores leakage, tolerances, parasitics, and source limitations. For simulation only, not construction or electrical safety guidance.

## Simulation

Run the [standalone Python model](../simulations/rc-transient/simulation.py) from any directory; it writes CSV to stdout and requires only Python 3.10+. See [tests](../simulations/rc-transient/test_simulation.py). The local script is a new independent model. Change parameters in the script to compare hypotheses; results are synthetic, not measurements.

## Further reading

- [OpenStax textbook section](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits) — supports the conceptual model and assumptions; checked 2026-12-30.
