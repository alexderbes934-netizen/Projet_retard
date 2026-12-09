# 04 — FTP sécurisé avec vsftpd et TLS

Documentation du serveur FTP vsftpd configuré pour utiliser TLS.

## Installation

```bash
apt update
apt install vsftpd openssl -y
systemctl enable --now vsftpd
systemctl status vsftpd
```

## Configuration

Fichier principal :

```
/etc/vsftpd.conf
```

Tester la configuration après chaque modification :

```bash
systemctl restart vsftpd
systemctl status vsftpd
```

## TLS

Les essais précédents incluaient la désactivation de TLS 1.0 et l'autorisation de TLS 1.2 et TLS 1.3. Vérifiez les directives réellement prises en charge par la version installée avant de les recopier.

Ne publiez jamais la clé privée du certificat. Un certificat public peut également contenir des informations d'identification sur votre infrastructure.

## À compléter

- Configuration vsftpd expurgée des chemins privés et secrets.
- Mode FTP passif et plage de ports.
- Certificat public (sans clé privée).
- Comptes et permissions décrits sans mot de passe.
- Test de connexion TLS avec un client FTP.
