# Engineering Knowledge Base

A consolidated knowledge base for humans and AI agents.

## Engineering education and computational simulations

Explore draft educational references on robotics, forward and inverse kinematics, electrical engineering, RC circuit transients, mechanical engineering, elasticity and stress–strain relationships. The repository includes initial computational models alongside source references; civil and chemical engineering and energy systems now have draft models; aerospace engineering now has an initial educational force model.

Related: [Physics and Chemistry Knowledge Base](https://github.com/faheemkhaskheli9/Physical-Sciences-Knowledge-Base) and [Computer Science Knowledge Base](https://github.com/faheemkhaskheli9/Computer-Science-Knowledge-Base).

## Domains

- [robotics](robotics/README.md): draft; kinematics, feedback, trajectory scaling and bounded position feedback.
- [electrical-engineering](electrical-engineering/README.md): draft; RC transients, RLC response and low-pass filtering.
- [mechanical-engineering](mechanical-engineering/README.md): draft; linear elasticity, beam deflection and damped dynamics.
- [civil-engineering](civil-engineering/README.md): draft; ideal beam and triangular truss equilibrium.
- [chemical-engineering](chemical-engineering/README.md): draft; inert tracer mass balance and two-compartment response.
- [aerospace-engineering](aerospace-engineering/README.md): draft; ideal lift and drag coefficient scaling.
- [energy-systems](energy-systems/README.md): draft; solar and wind power conversion and storage accounting.

Start with each domain's index, agent guide and sources. Run tools from its own directory. See [migration record](migration.json) for historical provenance. All listed domains have starter content.

## Validation

Run `python check_simulations.py` from the repository root to run each model's tests independently and check its CSV output. No dependencies beyond Python 3.10+.

Browse the [public knowledge base directory](https://github.com/faheemkhaskheli9/KnowledgeBase) for other disciplines.
