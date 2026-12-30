# Illustrative solar and wind power conversion

Status: draft
Tags: solar photovoltaic; wind kinetic flux; efficiency; power coefficient

## Concepts

For synthetic plane-of-array irradiance G, effective PV area A and efficiency η, P=GAη. For wind crossing a rotor disk, ideal available kinetic power is ½ρAv³, and captured aerodynamic power is Cp times that amount; Cp≤16/27 in the ideal actuator-disk model. Electrical output further depends on conversion losses; real turbines have cut-in, rated and cut-out regions.

## Worked example

A hypothetical 2 m² PV area at 500 W/m² and η=0.2 yields 200 W. With fixed rotor area, density and Cp, doubling modeled wind speed raises captured power eightfold.

## Limitations and safety

Instantaneous idealized equations with synthetic inputs; no real equipment selection, production guarantees, site forecasts, electrical installation or safety guidance.

## Simulation

Run [simulation.py](../simulations/renewable-power/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/renewable-power/test_simulation.py) check model properties. New independent educational demonstration.

## Further reading

- [US Department of Energy — Small Wind Guidebook](https://www.energy.gov/cmei/systems/windexchange/small-wind-guidebook) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
- [US DOE Solar Photovoltaic Performance and Efficiency Basics](https://www.energy.gov/cmei/systems/solar-photovoltaic-performance-and-efficiency-basics) — photovoltaic efficiency.
