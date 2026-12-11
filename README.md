# Server Report

Reads `servers.json`, counts running/stopped servers, finds missing owner tags and servers with CPU >= 80%, and exports high-CPU servers to `report.csv`.

## Requirements
Python 3.10 or newer. No third-party dependencies.

## Run
```bash
python inventory.py
```
Run from the project folder. `report.csv` is generated in that folder. If `servers.json` is missing, the script prints an error and exits with status 1.
