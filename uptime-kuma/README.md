# 06 — Uptime Kuma : supervision et tableau de bord GitHub

Cette partie regroupe Uptime Kuma, la collecte automatique de ses métriques et un tableau de bord web publié avec GitHub Pages.

## Voir le tableau de bord
Après activation de GitHub Pages et le premier déploiement, le tableau sera disponible à :
`https://alexderbes934-netizen.github.io/Projet_retard/`

Le tableau affiche les sondes, leurs états UP/DOWN, les temps de réponse, une bande d'historique par sonde et une courbe de latence sélectionnable. La page recharge les données toutes les minutes ; la collecte et l'envoi depuis Debian sont planifiés toutes les 5 minutes.

## Contenu
- `site/index.html` : interface web inspirée du tableau de bord Uptime Kuma.
- `site/data/` : données JSON servies par le site.
- `export_metrics.py` : export Prometheus, historique des 7 derniers jours, publication Git.
- `data/latest.json`, `data/history.json`, `data/history.csv` : résultats et historique.
- `uptime-kuma-export.service` / `uptime-kuma-export.timer` : planification systemd.
- `.env.example` : modèle de configuration locale ; le vrai fichier `.env` est ignoré par Git.

## Activer GitHub Pages
Dans le dépôt GitHub : **Settings → Pages → Build and deployment → Source → GitHub Actions**. Le workflow `.github/workflows/uptime-kuma-pages.yml` publiera automatiquement le contenu de `site/` à chaque mise à jour des données.

## Installer sur Debian 13
```bash
apt update
apt install -y git python3
git clone https://github.com/alexderbes934-netizen/Projet_retard.git /opt/Projet_retard
cd /opt/Projet_retard/uptime-kuma
cp .env.example .env
nano .env
chmod 600 .env
```
Configure dans `.env` l'URL de l'endpoint Prometheus et, uniquement si nécessaire, les informations d'authentification.

## Authentification GitHub
Configure une clé SSH dédiée ou un jeton GitHub limité à ce dépôt avec les droits Contents en lecture/écriture. Le secret doit rester hors du dépôt. Le compte exécutant systemd doit pouvoir faire `git push` sans interaction.

## Test et activation
```bash
cd /opt/Projet_retard
git pull
git push
cd /opt/Projet_retard/uptime-kuma
python3 export_metrics.py
```
Après un test manuel réussi :
```bash
cp uptime-kuma-export.service /etc/systemd/system/
cp uptime-kuma-export.timer /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now uptime-kuma-export.timer
systemctl list-timers uptime-kuma-export.timer
```
Journaux : `journalctl -u uptime-kuma-export.service -n 50 --no-pager`.

## Confidentialité et limites
Les URL, adresses IP, noms d'hôtes et identifiants des moniteurs ne sont pas exportés. Les noms et types de sondes, états et temps de réponse sont publics. Le site GitHub Pages est public : ne donne pas de noms confidentiels à tes sondes. La collecte est toutes les 5 minutes, donc ce n'est pas un flux temps réel seconde par seconde. L'historique JSON conserve au maximum 7 jours à raison d'une collecte toutes les 5 minutes.

## Mettre à jour une installation existante après le renommage du dossier

Si le service est déjà installé sur Debian, arrêter le minuteur et le service, puis copier la configuration locale vers le nouveau dossier après avoir synchronisé le dépôt. Exécuter les commandes en tant que compte qui possède le dépôt et dispose de l’accès GitHub.

```bash
sudo systemctl stop uptime-kuma-export.timer uptime-kuma-export.service
cd /opt/Projet_retard
git pull --ff-only
if [ -f 06-uptime-kuma/.env ] && [ ! -f uptime-kuma/.env ]; then
  sudo install -m 600 06-uptime-kuma/.env uptime-kuma/.env
fi
sudo install -m 644 uptime-kuma/uptime-kuma-export.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl start uptime-kuma-export.service
```

Si `git pull --ff-only` signale des commits locaux, résoudre cet écart avant de poursuivre. Une fois l’export testé, redémarrer le minuteur avec `sudo systemctl enable --now uptime-kuma-export.timer`.
