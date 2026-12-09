# 02 — DNS

Documentation du service DNS et des enregistrements utilisés dans le laboratoire.

## Types d'enregistrements courants

| Type | Rôle |
|---|---|
| A | Associe un nom à une adresse IPv4 |
| AAAA | Associe un nom à une adresse IPv6 |
| CNAME | Alias vers un autre nom DNS |
| MX | Serveur de messagerie d'un domaine |
| NS | Serveur faisant autorité pour une zone |
| PTR | Résolution inverse d'une adresse IP |
| TXT | Texte, vérifications et politiques de domaine |
| SOA | Informations principales d'une zone |

## Outils de diagnostic

```bash
apt install dnsutils -y
dig example.test A
dig example.test MX
nslookup example.test
host example.test
```

Remplacez `example.test` par le domaine de votre laboratoire.

## À compléter

- Logiciel DNS réellement utilisé (Bind9, dnsmasq, autre).
- Nom de domaine interne.
- Fichiers de zones et de configuration expurgés de toute donnée sensible.
- Enregistrements directs et inverses.
- Tests avec `dig`.
