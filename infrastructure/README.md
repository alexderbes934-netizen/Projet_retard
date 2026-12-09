# Debian 13 Homelab

Documentation d'un laboratoire informatique personnel basé sur **Debian 13**, virtualisé avec **Hyper-V**.

> Ce dépôt rassemble les procédures d'installation, de configuration, de validation et de dépannage des services du laboratoire. Les exemples doivent être adaptés à l'adressage IP et à l'environnement local avant utilisation.

## Architecture du dépôt

| Dossier | Contenu |
|---|---|
| [01-dhcp-kea](01-dhcp-kea/) | Serveur DHCP IPv4 avec Kea |
| [02-dns](02-dns/) | Service DNS et enregistrements |
| [03-nginx](03-nginx/) | Serveur Web Nginx |
| [04-vsftpd](04-vsftpd/) | Serveur FTP sécurisé par TLS |
| [05-zerotier](05-zerotier/) | Accès réseau distant avec ZeroTier |
| [06-uptime-kuma](../06-uptime-kuma/) | Supervision et disponibilité des services |
| [database](database/) | Base de données MariaDB |

## Environnement

- Système invité : Debian GNU/Linux 13
- Hyperviseur : Microsoft Hyper-V
- Interface réseau observée dans la VM : `ens18`
- Services travaillés : Kea DHCP, DNS, Nginx, vsftpd avec TLS, ZeroTier, Uptime Kuma et MariaDB
- Docker a également été utilisé dans l'environnement.

## Objectifs

- Documenter les installations et configurations.
- Conserver des exemples reproductibles.
- Décrire les contrôles de fonctionnement et les commandes de diagnostic.
- Centraliser les procédures de maintenance.

## Sécurité

**Ne publiez jamais** de mots de passe, clés privées, certificats privés, jetons d'accès, fichiers `.env`, sauvegardes de bases de données contenant des données réelles ou configurations contenant des secrets.

Les fichiers de ce dépôt sont des exemples de documentation. Remplacez les valeurs fictives (adresses IP, domaines, interfaces, mots de passe) par les valeurs de votre environnement uniquement sur votre machine.

## Utilisation

Chaque dossier contient un guide dédié. Lisez-le entièrement avant d'exécuter les commandes. Vérifiez les noms d'interfaces, les adresses IP, les versions des paquets et les chemins de configuration de votre installation.

## État de la documentation

La structure initiale et les guides de démarrage sont en place. Les configurations exactes doivent être ajoutées après vérification des fichiers réellement utilisés dans la VM, afin de ne pas publier de paramètres inexacts ou sensibles.

## Tableau de bord Uptime Kuma

Le tableau de bord public des sondes, états, historiques et temps de réponse sera disponible via [GitHub Pages](https://alexderbes934-netizen.github.io/Projet_retard/) après activation de Pages dans Settings → Pages → Source : GitHub Actions.

Les fichiers du tableau et son export automatique sont dans [06-uptime-kuma](../06-uptime-kuma/).

## Licence

Aucune licence n'est définie pour le moment. Ajoutez un fichier de licence si vous souhaitez autoriser explicitement la réutilisation du contenu.
