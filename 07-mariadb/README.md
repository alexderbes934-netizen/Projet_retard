# 07 — Base de données MariaDB

Documentation de l'installation et de l'administration de MariaDB.

## Installation

```bash
apt update
apt install mariadb-server mariadb-client -y
systemctl enable --now mariadb
systemctl status mariadb
```

## Connexion locale

```bash
mariadb
```

## Commandes SQL utiles

```sql
SHOW DATABASES;
CREATE DATABASE homelab CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'homelab_user'@'localhost' IDENTIFIED BY 'REMPLACER_PAR_UN_SECRET_FORT';
GRANT ALL PRIVILEGES ON homelab.* TO 'homelab_user'@'localhost';
FLUSH PRIVILEGES;
```

Remplacez le mot de passe d'exemple par un secret robuste. N'enregistrez jamais ce secret dans Git.

## Vérification

```bash
systemctl status mariadb
mariadb -e "SHOW DATABASES;"
```

## À compléter

- Bases et tables réellement créées (schéma uniquement, sans données).
- Utilisateurs et privilèges (sans mots de passe).
- Paramètres de sauvegarde et restauration.
- Configuration réseau, si l'accès distant est nécessaire.
