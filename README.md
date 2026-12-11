# Server Report

A lightweight Python tool for checking server health and inventory data. It reads a JSON server list, summarizes running and stopped servers, 
identifies missing owner tags, and exports servers with high CPU utilization to CSV.

# Features
Counts total, running, and stopped servers.
Identifies servers without an `owner` tag.
Flags servers with CPU utilization of 80% or higher.
Exports flagged servers to `report.csv`.
Handles a missing or unreadable JSON input with a clear error message.

# Tech stack

Python 3.10+, standard library (`json`, `csv`, `pathlib`). No external dependencies.
Project structure
```text
server-report/
├── inventory.py       # Inventory analysis and CSV export
├── servers.json       # Sample server data
├── report.csv         # Generated high-CPU report
├── README.md
└── .gitignore
```
# Getting started
Clone the repository and enter the project directory:
```bash
   git clone https://github.com/YOUR-USERNAME/server-report.git
   cd server-report
   ```
# Run the report:
```bash
   python inventory.py
   ```
On systems where `python` is unavailable, use `python3`.

# Sample output
```text
Servers: 7
Running: 5
Stopped: 2
Missing owner tag: web-03, cache-01
High CPU (80%+): web-01, cache-01
Report saved to report.csv
```
CSV output
`report.csv` includes one row per high-CPU server:
```csv
name,env,status,cpu
web-01,prod,running,91
cache-01,prod,running,83
```
# How it works
The program loads `servers.json`, counts server states, checks each record's nested `tags` dictionary for an owner, filters servers at or above the CPU threshold,
and writes the flagged records to a CSV file.

# Error handling
If `servers.json` is missing, the program prints a clear error and exits with status code 1 rather than displaying a traceback.
Notes
The included server data is sample data. CPU values are snapshots, not continuous monitoring metrics. The 80% threshold is defined by this project's requirements.

Reads `servers.json`, counts running/stopped servers, finds missing owner tags and servers with CPU >= 80%, and exports high-CPU servers to `report.csv`.

## Requirements
Python 3.10 or newer. No third-party dependencies.

## Run
```bash
python inventory.py
```
Run from the project folder. `report.csv` is generated in that folder. If `servers.json` is missing, the script prints an error and exits with status 1.


# Author

[Andy Olisaemeka ==> emmeker@gmail.com]
