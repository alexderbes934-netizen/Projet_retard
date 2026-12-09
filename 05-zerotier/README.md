# 05 — Accès distant avec ZeroTier

Documentation de l'accès réseau distant via ZeroTier.

## Principe

ZeroTier crée un réseau virtuel chiffré entre les appareils autorisés. Il permet d'accéder à une machine du laboratoire à distance sans exposer directement tous les services sur Internet.

## Installation

Utilisez les instructions officielles adaptées à Debian depuis le site de ZeroTier : https://www.zerotier.com/download/

## Contrôles utiles

```bash
systemctl status zerotier-one
zerotier-cli status
zerotier-cli listnetworks
```

L'adhésion à un réseau nécessite son identifiant. Ne publiez pas d'informations privées relatives à votre compte ou à votre réseau.

## À compléter

- Procédure d'installation réellement utilisée.
- Identifiant du réseau masqué dans les exemples.
- Validation de l'appareil dans la console ZeroTier.
- Tests de connectivité et règles de pare-feu.
- Schéma d'accès distant expurgé des informations privées.
