#!/usr/bin/env python3
"""Export Uptime Kuma Prometheus metrics and keep a small public dashboard history."""
import base64, csv, json, os, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
DATA = ROOT / "data"
SITE_DATA = ROOT / "site" / "data"
MAX_POINTS = 2016  # 7 days at a 5-minute interval

def load_env():
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))

def parse_labels(raw):
    return {m.group(1): bytes(m.group(2), "utf-8").decode("unicode_escape")
            for m in re.finditer(r'([A-Za-z_][A-Za-z0-9_]*)="((?:\\.|[^"])*)"', raw)}

def parse_metrics(payload):
    monitors = {}
    pattern = re.compile(r'^(monitor_status|monitor_response_time|monitor_cert_days_remaining|monitor_cert_is_valid)\{(.*?)\}\s+([-+0-9.eE]+)')
    for line in payload.splitlines():
        match = pattern.match(line)
        if not match:
            continue
        metric, raw_labels, raw_value = match.groups()
        labels = parse_labels(raw_labels)
        # Do not publish monitor IDs, URLs, IPs or hostnames.
        name = labels.get("monitor_name") or "Sonde sans nom"
        item = monitors.setdefault(name, {"name": name, "type": labels.get("monitor_type", "unknown")})
        value = float(raw_value)
        if metric == "monitor_status":
            item.update(status_value=value, status="UP" if value == 1 else "DOWN" if value == 0 else "UNKNOWN")
        elif metric == "monitor_response_time":
            item["response_time_ms"] = value
        elif metric == "monitor_cert_days_remaining":
            item["certificate_days_remaining"] = value
        elif metric == "monitor_cert_is_valid":
            item["certificate_valid"] = bool(value)
    return sorted(monitors.values(), key=lambda x: (x.get("status") != "DOWN", x["name"].lower()))

def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def main():
    load_env()
    base = os.getenv("KUMA_URL", "http://127.0.0.1:3001").rstrip("/")
    req = Request(base + "/metrics", headers={"User-Agent": "Projet-retard-UptimeKuma-export/2.0"})
    username, password = os.getenv("KUMA_USERNAME", ""), os.getenv("KUMA_PASSWORD", "")
    if password:
        auth = base64.b64encode(f"{username}:{password}".encode()).decode()
        req.add_header("Authorization", "Basic " + auth)
    try:
        with urlopen(req, timeout=20) as response:
            monitors = parse_metrics(response.read().decode("utf-8"))
    except Exception as exc:
        print(f"Erreur de lecture de /metrics : {exc}", file=sys.stderr)
        return 1
    if not monitors:
        print("Aucune métrique reconnue dans /metrics.", file=sys.stderr)
        return 2

    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    DATA.mkdir(exist_ok=True)
    snapshot = {
        "updated_at": now, "source": "Uptime Kuma Prometheus metrics",
        "monitor_count": len(monitors),
        "up": sum(m.get("status") == "UP" for m in monitors),
        "down": sum(m.get("status") == "DOWN" for m in monitors),
        "monitors": monitors
    }
    write_json(DATA / "latest.json", snapshot)

    history_path = DATA / "history.json"
    if history_path.exists():
        try:
            history = json.loads(history_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            history = {"generated_at": now, "series": {}}
    else:
        history = {"generated_at": now, "series": {}}
    series = history.setdefault("series", {})
    for monitor in monitors:
        points = series.setdefault(monitor["name"], [])
        points.append({"timestamp": now, "status": monitor.get("status", "UNKNOWN"),
                       "response_time_ms": monitor.get("response_time_ms")})
        series[monitor["name"]] = points[-MAX_POINTS:]
    history["generated_at"] = now
    write_json(history_path, history)

    csv_path = DATA / "history.csv"
    is_new = not csv_path.exists()
    with csv_path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if is_new:
            writer.writerow(["timestamp_utc", "monitor_name", "status", "response_time_ms"])
        for monitor in monitors:
            writer.writerow([now, monitor["name"], monitor.get("status", "UNKNOWN"), monitor.get("response_time_ms", "")])

    write_json(SITE_DATA / "latest.json", snapshot)
    write_json(SITE_DATA / "history.json", history)

    subprocess.run(["git", "-C", str(REPO), "add",
        "06-uptime-kuma/data/latest.json", "06-uptime-kuma/data/history.json",
        "06-uptime-kuma/data/history.csv", "06-uptime-kuma/site/data/latest.json",
        "06-uptime-kuma/site/data/history.json"], check=True)
    if subprocess.run(["git", "-C", str(REPO), "diff", "--cached", "--quiet"]).returncode == 0:
        print(f"Aucun changement à publier ({len(monitors)} sondes).")
        return 0
    subprocess.run(["git", "-C", str(REPO), "commit", "-m", f"chore: update Uptime Kuma dashboard {now}"], check=True)
    subprocess.run(["git", "-C", str(REPO), "push"], check=True)
    print(f"Publié : {len(monitors)} sondes, {snapshot['up']} UP, {snapshot['down']} DOWN.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
