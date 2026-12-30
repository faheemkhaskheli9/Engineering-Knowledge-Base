# Ideal storage energy accounting

Status: draft
Tags: energy storage; state of charge; round trip efficiency; balance

## Concepts

An ideal energy ledger with bounded capacity stores η_c times accepted external energy; delivering energy removes output/η_d internally. The round-trip efficiency for a complete isolated cycle is η_cη_d. Charging and discharge are separate steps.

## Worked example

With invented capacity=1, efficiencies 0.8 and 0.9, charging one normalized input unit stores 0.8 and subsequently releasing the full stored energy delivers 0.72.

## Limitations and safety

Normalized accounting, not a battery control system. No voltage, power, thermal, aging, state estimation or equipment sizing model.

## Simulation

Run [simulation.py](../simulations/storage-energy-accounting/simulation.py) with Python 3.10+. Standard-library-only educational CSV; [tests](../simulations/storage-energy-accounting/test_simulation.py) verify model properties.

## Further reading

- [US Department of Energy — energy storage basics](https://www.energy.gov/cmei/systems/energy-storage-basics) — foundational concept; checked 2026-12-30. Original teaching example; independent review pending.
