# 06 — Uptime Kuma : supervision et publication GitHub

Ce dossier documente Uptime Kuma et contient l'export automatique de ses résultats vers ce dépôt GitHub.

## Contenu
- `export_metrics.py` : lit les métriques Prometheus d'Uptime Kuma et publie les résultats.
- `.env.example` : modèle de configuration locale (les vrais secrets restent dans `.env`, ignoré par Git).
- `uptime-kuma-export.service` et `uptime-kuma-export.timer` : exécution automatique toutes les 5 minutes.
- `data/latest.json` : dernier état des sondes.
- `data/history.csv` : historique horodaté des états et temps de réponse.

Les URL, adresses IP, noms d'hôtes et identifiants des moniteurs ne sont pas exportés. Les noms des sondes et leurs types le sont : ne leur donne pas de nom confidentiel dans un dépôt public.

## 1. Déploiement Uptime Kuma avec Docker

Si Uptime Kuma n'est pas déjà installé :
```bash
docker volume create uptime-kuma
docker run -d --restart=always \
  -p 3001:3001 \
  -v uptime-kuma:/app/data \
  --name uptime-kuma \
  louislam/uptime-kuma:2
```

Interface : `http://ADRESSE_DU_SERVEUR:3001`

Contrôles :
```bash
docker ps
docker logs --tail=100 uptime-kuma
```

Si Uptime Kuma est déjà en service, ne relance pas cette commande : conserve ton installation actuelle.

## 2. Activer et tester les métriques

Dans l'interface Uptime Kuma, active l'endpoint Prometheus dans les paramètres si cette option est disponible dans ta version.

Sur Debian :
```bash
curl -i http://127.0.0.1:3001/metrics
```

Il faut obtenir une réponse HTTP réussie contenant des métriques telles que `monitor_status` et `monitor_response_time`. Si l'endpoint n'existe pas dans ta version, l'exporteur ne pourra pas fonctionner tel quel.

## 3. Installer l'exporteur sur Debian 13

```bash
apt update
apt install -y git python3
git clone https://github.com/alexderbes934-netizen/Projet_retard.git /opt/Projet_retard
cd /opt/Projet_retard/06-uptime-kuma
cp .env.example .env
nano .env
chmod 600 .env
```

Dans `.env`, configure l'adresse locale de Kuma :
```ini
KUMA_URL=http://127.0.0.1:3001
KUMA_USERNAME=
KUMA_PASSWORD=
```

Si ton endpoint exige une authentification HTTP Basic, renseigne les identifiants attendus. Ne colle jamais de mot de passe ou de jeton dans un fichier suivi par Git.

## 4. Autoriser la publication sur GitHub

Le dépôt doit être cloné avec un accès permettant `git push` sans interaction. Utilise de préférence une clé SSH dédiée ou un jeton à droits minimaux limité à ce dépôt (Contents : Read and write). Conserve le secret hors du dépôt.

Vérifie l'accès :
```bash
cd /opt/Projet_retard
git remote -v
git push
```

## 5. Tester une publication manuelle

```bash
cd /opt/Projet_retard/06-uptime-kuma
python3 export_metrics.py
```

Après réussite, les fichiers `data/latest.json` et `data/history.csv` doivent être mis à jour sur GitHub.

## 6. Activer l'automatisation toutes les 5 minutes

```bash
cp /opt/Projet_retard/06-uptime-kuma/uptime-kuma-export.service /etc/systemd/system/
cp /opt/Projet_retard/06-uptime-kuma/uptime-kuma-export.timer /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now uptime-kuma-export.timer
systemctl list-timers uptime-kuma-export.timer
```

Pour lancer immédiatement un essai :
```bash
systemctl start uptime-kuma-export.service
```

Pour consulter les journaux :
```bash
journalctl -u uptime-kuma-export.service -n 50 --no-pager
```

## Données publiées et limites

- `latest.json` contient le dernier état des sondes, leur temps de réponse et l'heure UTC de l'export.
- `history.csv` ajoute une ligne par sonde et par exécution. Le fichier grossit dans le temps ; prévois un archivage si le laboratoire tourne longtemps.
- La disponibilité des métriques et leurs noms dépendent de la version et de la configuration Uptime Kuma.
- Les unités systemd de cet exemple s'exécutent en root pour simplifier le premier déploiement. Un compte système dédié pourra être mis en place ensuite.
