#!/usr/bin/env python3
import base64,csv,json,os,re,subprocess,sys
from datetime import datetime,timezone
from pathlib import Path
from urllib.request import Request,urlopen
ROOT=Path(__file__).resolve().parent
DATA=ROOT/"data"
def env():
 p=ROOT/".env"
 if p.exists():
  for line in p.read_text().splitlines():
   if line.strip() and not line.lstrip().startswith("#") and "=" in line:
    k,v=line.split("=",1); os.environ.setdefault(k.strip(),v.strip().strip('"').strip("'"))
def labels(s):
 return {m.group(1):bytes(m.group(2),"utf-8").decode("unicode_escape") for m in re.finditer(r'([A-Za-z_][A-Za-z0-9_]*)="((?:\\.|[^"])*)"',s)}
def parse(text):
 out={}
 for line in text.splitlines():
  m=re.match(r'^(monitor_status|monitor_response_time|monitor_cert_days_remaining|monitor_cert_is_valid)\\{(.*?)\\}\\s+([-+0-9.eE]+)',line)
  if not m: continue
  metric,raw,val=m.groups(); lab=labels(raw); name=lab.get("monitor_name","Sonde sans nom")
  item=out.setdefault(name,{"name":name,"type":lab.get("monitor_type","unknown")}); n=float(val)
  if metric=="monitor_status": item.update(status_value=n,status="UP" if n==1 else "DOWN" if n==0 else "UNKNOWN")
  elif metric=="monitor_response_time": item["response_time_ms"]=n
  elif metric=="monitor_cert_days_remaining": item["certificate_days_remaining"]=n
  elif metric=="monitor_cert_is_valid": item["certificate_valid"]=bool(n)
 return sorted(out.values(),key=lambda x:(x.get("status")!="DOWN",x["name"].lower()))
def main():
 env(); base=os.getenv("KUMA_URL","http://127.0.0.1:3001").rstrip("/")
 req=Request(base+"/metrics",headers={"User-Agent":"Projet-retard-UptimeKuma-export/1.0"})
 password=os.getenv("KUMA_PASSWORD",""); username=os.getenv("KUMA_USERNAME","")
 if password: req.add_header("Authorization","Basic "+base64.b64encode((username+":"+password).encode()).decode())
 try:
  with urlopen(req,timeout=20) as r: monitors=parse(r.read().decode())
 except Exception as e: print("Erreur /metrics:",e,file=sys.stderr); return 1
 if not monitors: print("Aucune métrique reconnue. Vérifie l'activation de /metrics.",file=sys.stderr); return 2
 stamp=datetime.now(timezone.utc).isoformat(timespec="seconds"); DATA.mkdir(exist_ok=True)
 snapshot={"updated_at":stamp,"source":"Uptime Kuma Prometheus metrics","monitor_count":len(monitors),"up":sum(x.get("status")=="UP" for x in monitors),"down":sum(x.get("status")=="DOWN" for x in monitors),"monitors":monitors}
 (DATA/"latest.json").write_text(json.dumps(snapshot,ensure_ascii=False,indent=2)+"\n")
 csvfile=DATA/"history.csv"; new=not csvfile.exists()
 with csvfile.open("a",newline="",encoding="utf-8") as f:
  w=csv.writer(f)
  if new: w.writerow(["timestamp_utc","monitor_name","status","response_time_ms"])
  for x in monitors: w.writerow([stamp,x["name"],x.get("status","UNKNOWN"),x.get("response_time_ms","")])
 repo=ROOT.parent.parent
 subprocess.run(["git","-C",str(repo),"add","08-supervision-uptime-kuma/data/latest.json","08-supervision-uptime-kuma/data/history.csv"],check=True)
 if subprocess.run(["git","-C",str(repo),"diff","--cached","--quiet"]).returncode==0: print("Aucun changement à publier."); return 0
 subprocess.run(["git","-C",str(repo),"commit","-m","chore: update Uptime Kuma metrics "+stamp],check=True)
 subprocess.run(["git","-C",str(repo),"push"],check=True)
 print("Publié:",len(monitors),"sondes;",snapshot["up"],"UP;",snapshot["down"],"DOWN"); return 0
if __name__=="__main__": raise SystemExit(main())
