#!/usr/bin/env python3
"""Publish a privacy-conscious snapshot of Uptime Kuma Prometheus metrics."""
import base64
import csv
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
DATA = ROOT / "data"

def load_env():
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))

def parse_labels(raw):
    return {
        match.group(1): bytes(match.group(2), "utf-8").decode("unicode_escape")
        for match in re.finditer(r'([A-Za-z_][A-Za-z0-9_]*)="((?:\\.|[^"])*)"', raw)
    }

def parse_metrics(payload):
    monitors = {}
    pattern = re.compile(
        r'^(monitor_status|monitor_response_time|monitor_cert_days_remaining|monitor_cert_is_valid)\{(.*?)\}\s+([-+0-9.eE]+)'
    )
    for line in payload.splitlines():
        match = pattern.match(line)
        if not match:
            continue
        metric, raw_labels, raw_value = match.groups()
        labels = parse_labels(raw_labels)
        # Keep names/types only. Never export URLs, IPs, hostnames or monitor IDs.
        name = labels.get("monitor_name") or "Sonde sans nom"
        item = monitors.setdefault(name, {"name": name, "type": labels.get("monitor_type", "unknown")})
        value = float(raw_value)
        if metric == "monitor_status":
            item["status_value"] = value
            item["status"] = "UP" if value == 1 else "DOWN" if value == 0 else "UNKNOWN"
        elif metric == "monitor_response_time":
            item["response_time_ms"] = value
        elif metric == "monitor_cert_days_remaining":
            item["certificate_days_remaining"] = value
        elif metric == "monitor_cert_is_valid":
            item["certificate_valid"] = bool(value)
    return sorted(monitors.values(), key=lambda item: (item.get("status") != "DOWN", item["name"].lower()))

def main():
    load_env()
    base_url = os.getenv("KUMA_URL", "http://127.0.0.1:3001").rstrip("/")
    request = Request(base_url + "/metrics", headers={"User-Agent": "Projet-retard-UptimeKuma-export/1.0"})
    username = os.getenv("KUMA_USERNAME", "")
    password = os.getenv("KUMA_PASSWORD", "")
    if password:
        credentials = base64.b64encode(f"{username}:{password}".encode()).decode()
        request.add_header("Authorization", "Basic " + credentials)

    try:
        with urlopen(request, timeout=20) as response:
            monitors = parse_metrics(response.read().decode("utf-8"))
    except Exception as error:
        print(f"Erreur lors de la lecture de /metrics : {error}", file=sys.stderr)
        return 1

    if not monitors:
        print("Aucune métrique de sonde reconnue. Vérifie l'endpoint /metrics et la version de Kuma.", file=sys.stderr)
        return 2

    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    DATA.mkdir(exist_ok=True)
    snapshot = {
        "updated_at": timestamp,
        "source": "Uptime Kuma Prometheus metrics",
        "monitor_count": len(monitors),
        "up": sum(item.get("status") == "UP" for item in monitors),
        "down": sum(item.get("status") == "DOWN" for item in monitors),
        "monitors": monitors,
    }
    (DATA / "latest.json").write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    history = DATA / "history.csv"
    is_new = not history.exists()
    with history.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if is_new:
            writer.writerow(["timestamp_utc", "monitor_name", "status", "response_time_ms"])
        for item in monitors:
            writer.writerow([timestamp, item["name"], item.get("status", "UNKNOWN"), item.get("response_time_ms", "")])

    subprocess.run(
        ["git", "-C", str(REPO), "add",
         "06-uptime-kuma/data/latest.json", "06-uptime-kuma/data/history.csv"],
        check=True,
    )
    if subprocess.run(["git", "-C", str(REPO), "diff", "--cached", "--quiet"]).returncode == 0:
        print(f"Aucun changement à publier ({len(monitors)} sondes).")
        return 0

    subprocess.run(["git", "-C", str(REPO), "commit", "-m", f"chore: update Uptime Kuma metrics {timestamp}"], check=True)
    subprocess.run(["git", "-C", str(REPO), "push"], check=True)
    print(f"Publié : {len(monitors)} sondes, {snapshot['up']} UP, {snapshot['down']} DOWN.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
