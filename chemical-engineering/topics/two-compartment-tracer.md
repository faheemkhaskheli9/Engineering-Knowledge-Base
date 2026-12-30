# Two-compartment inert tracer response

Status: draft
Tags: mass balance; series compartments; transient mixing; conservation

## Concepts

For two abstract equal well-mixed compartments in series, normalized inlet step from zero to one gives dimensionless responses x₁=1−exp(−t), x₂=1−(1+t)exp(−t). Both approach one; the second lags the first.

## Worked example

At normalized t=1, first and second states are approximately 0.632 and 0.264.

## Limitations and safety

Only a nonreactive, dimensionless mathematical tracer, no actual process materials, reactors, operating conditions, hazardous synthesis or plant design.

## Simulation

Run [simulation.py](../simulations/two-compartment-tracer/simulation.py) with Python 3.10+. Standard-library-only educational CSV; [tests](../simulations/two-compartment-tracer/test_simulation.py) verify model properties.

## Further reading

- [Engineering LibreTexts — unsteady-state operations mass balance](https://eng.libretexts.org/Bookshelves/Chemical_Engineering/Foundations_of_Chemical_and_Biological_Engineering_I_%28Verret_Qiao_Barghout%29/05%3A_Unsteady-state_Operations_and_Process_Control/5.05%3A_Unsteady-state_Operations_and_Process_Control_Review) — foundational concept; checked 2026-12-30. Original teaching example; independent review pending.
