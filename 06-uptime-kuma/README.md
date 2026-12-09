# 06 — Supervision avec Uptime Kuma

Documentation de la supervision des équipements et services du laboratoire.

## Déploiement avec Docker

Si Docker est installé, Uptime Kuma peut être déployé avec l'image officielle. Exemple de lancement simple :

```bash
docker volume create uptime-kuma
docker run -d --restart=always \
  -p 3001:3001 \
  -v uptime-kuma:/app/data \
  --name uptime-kuma \
  louislam/uptime-kuma:2
```

Vérifiez la version disponible et les recommandations du projet officiel avant un déploiement durable.

Interface Web : `http://ADRESSE_DU_SERVEUR:3001`

## Contrôles

```bash
docker ps
docker logs --tail=100 uptime-kuma
```

## À compléter

- Méthode de déploiement réellement retenue.
- Liste des moniteurs (sans publier d'URL privées).
- Fréquence et méthode de contrôle.
- Notifications configurées, sans jetons ni adresses personnelles.
- Politique de sauvegarde du volume de données.
