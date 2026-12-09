# 03 — Serveur Web Nginx

Documentation du serveur Web Nginx sur Debian 13.

## Installation

```bash
apt update
apt install nginx -y
systemctl enable --now nginx
systemctl status nginx
```

## Organisation Debian

- Configuration principale : `/etc/nginx/nginx.conf`
- Sites disponibles : `/etc/nginx/sites-available/`
- Sites activés : `/etc/nginx/sites-enabled/`
- Racine Web par défaut : `/var/www/html`

## Vérification

```bash
nginx -t
systemctl reload nginx
curl -I http://127.0.0.1
ls -l /etc/nginx/sites-enabled/
```

Avant de publier une configuration de site, retirez les noms internes, chemins privés et éventuels secrets.

## À compléter

- Fichier de site réellement utilisé.
- Nom DNS et adresse d'accès.
- Racine documentaire.
- Configuration TLS/HTTPS, si activée.
- Résultat des tests HTTP.
