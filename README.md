# PCB-Management-Simulator
A Python-based Process Control Block Management Simulator.

## Member 1 — PCB & Data Management

The PCB model, validated CRUD manager and 25-process dataset are available as independent modules. Run `python member1_demo.py` for the data-module demo and `python -m unittest discover -s tests -v` for its tests. The existing `python main.py` GUI entry point is preserved.

See [module documentation](docs/member1/README.md), [integration notes](docs/member1/INTEGRATION.md), [dataset report](data/DATASET_REPORT.md), and [verification](docs/member1/PUBLISH_VERIFICATION.md). The existing GUI is not yet wired to this manager.
