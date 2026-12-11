import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def load_servers(path):
    try:
        with path.open(encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: missing input file: {path.name}")
        return None
    except (json.JSONDecodeError, OSError) as exc:
        print(f"Error reading {path.name}: {exc}")
        return None


def count_statuses(servers):
    running = sum(server["status"] == "running" for server in servers)
    stopped = sum(server["status"] == "stopped" for server in servers)
    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")


def find_missing_owners(servers):
    missing = [s["name"] for s in servers if not s.get("tags", {}).get("owner")]
    print("Missing owner tag: " + (", ".join(missing) or "None"))
    return missing


def find_high_cpu(servers):
    flagged = [s for s in servers if s["cpu"] >= 80]
    print("High CPU (80%+): " + (", ".join(s["name"] for s in flagged) or "None"))
    return flagged


def save_report(flagged, path):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "env", "status", "cpu"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(flagged)
    print(f"Report saved to {path.name}")


def main():
    servers = load_servers(BASE / "servers.json")
    if servers is None:
        return 1
    count_statuses(servers)
    find_missing_owners(servers)
    flagged = find_high_cpu(servers)
    save_report(flagged, BASE / "report.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
