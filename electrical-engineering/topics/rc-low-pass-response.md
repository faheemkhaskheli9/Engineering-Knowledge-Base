# Ideal RC low-pass frequency response

Status: draft
Tags: signals; low pass; transfer function; cutoff frequency; phase

## Concepts

An ideal series RC filter observed across its capacitor has H(jω)=1/(1+jωRC). For normalized frequency x=ωRC, magnitude=1/sqrt(1+x²) and phase=−atan(x).

## Worked example

At x=1, magnitude=1/√2 and phase=−π/4.

## Limitations and safety

Ideal linear steady-state model in normalized units; no circuit hardware, wiring or electrical safety advice.

## Simulation

Run [simulation.py](../simulations/rc-low-pass-response/simulation.py) with Python 3.10+. Standard-library-only educational CSV; [tests](../simulations/rc-low-pass-response/test_simulation.py) verify model properties.

## Further reading

- [OpenStax University Physics Vol. 2 Ch. 15 challenge problems](https://openstax.org/books/university-physics-volume-2/pages/15-challenge-problems) — foundational concept; checked 2026-12-30. Original teaching example; independent review pending.
