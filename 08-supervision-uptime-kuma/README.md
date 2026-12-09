# Publication automatique Uptime Kuma → GitHub

Export des métriques Prometheus d'Uptime Kuma vers ce dépôt, avec une exécution toutes les 5 minutes par systemd.

## Résultats
- `data/latest.json` : dernier état des sondes et temps de réponse.
- `data/history.csv` : historique horodaté des états et temps de réponse.

Les URL et adresses surveillées ne sont pas exportées. Les noms de sondes sont publiés : évite d'y mettre des informations confidentielles.

## Configuration sur Debian 13
1. Activer les métriques Prometheus dans les paramètres Uptime Kuma.
2. Tester localement : `curl -i http://127.0.0.1:3001/metrics`.
3. Cloner le dépôt dans `/opt/Projet_retard`.
4. Copier `.env.example` en `.env`, renseigner l'URL et l'authentification éventuelle, puis faire `chmod 600 .env`.
5. Configurer une authentification GitHub non interactive (clé SSH dédiée ou jeton à droits minimaux, conservé hors du dépôt).
6. Tester `python3 export_metrics.py`, puis activer le timer systemd.

Les détails de configuration et les commandes systemd sont décrits ci-dessous.

## Procédure complète
### Installer et configurer
```bash
apt update
apt install -y git python3
git clone https://github.com/alexderbes934-netizen/Projet_retard.git /opt/Projet_retard
cd /opt/Projet_retard/08-supervision-uptime-kuma
cp .env.example .env
nano .env
chmod 600 .env
```

Dans `.env`, mets l'URL de Kuma. Si l'endpoint demande une authentification, ajoute les identifiants/clé compatibles avec la configuration de ton instance. Ne partage jamais ce fichier.

### Autoriser GitHub
Configure une clé SSH dédiée ou un jeton GitHub à droits minimaux (accès Contents en lecture/écriture au seul dépôt). Ne mets jamais le secret dans Git. Configure l'authentification pour que `git push` fonctionne sans saisie interactive.

### Tester et activer
```bash
cd /opt/Projet_retard
git remote -v
git push
cd /opt/Projet_retard/08-supervision-uptime-kuma
python3 export_metrics.py
```

Après un test réussi :
```bash
cp uptime-kuma-export.service /etc/systemd/system/
cp uptime-kuma-export.timer /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now uptime-kuma-export.timer
systemctl list-timers uptime-kuma-export.timer
```

Journaux :
```bash
journalctl -u uptime-kuma-export.service -n 50 --no-pager
```

## Sécurité et limites
- Ne publie pas les URL/hostnames des sondes dans un dépôt public.
- Le CSV est append-only et grandit à chaque exécution ; pense à le purger/archiver périodiquement si le volume devient important.
- Les métriques disponibles dépendent de la version et de la configuration Uptime Kuma.
- Le timer est exécuté par root dans cet exemple ; on pourra ensuite créer un compte système dédié avec des droits limités.
