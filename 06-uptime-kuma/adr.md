# ADR — Publication des sondes Uptime Kuma sur GitHub

**Statut** — retenu et mis en place le 9 décembre 2026.

## Ce qu’on voulait obtenir

Les sondes Uptime Kuma vérifient si nos services répondent et mesurent leur temps de réponse. On voulait pouvoir consulter leur état depuis GitHub et ouvrir un tableau de bord web sans avoir besoin d’accéder à la VM Debian.

## Comment les données arrivent à l’écran

1. **Uptime Kuma** effectue les contrôles sur la VM Debian et met les mesures à disposition sur une adresse réservée à la collecte, appelée `/metrics`.
2. **L’exporteur sur la VM** lit cette adresse. Il enregistre le dernier état des sondes dans `latest.json` et leurs mesures précédentes dans `history.json`, puis envoie les fichiers au dépôt GitHub. Un minuteur lance cet export toutes les cinq minutes.
3. **GitHub Actions** se déclenche quand les fichiers arrivent sur la branche `main`. Il affiche un tableau texte dans le résumé de l’exécution et publie le site avec ses données.
4. **GitHub Pages** héberge le tableau de bord. Le navigateur lit les deux fichiers JSON pour afficher les sondes et tracer la courbe des temps de réponse.

## Pourquoi ça a bloqué

| Ce qu’on voyait | Ce qui se passait | Ce qu’on a fait |
| --- | --- | --- |
| Le déploiement GitHub Pages échouait alors que l’envoi de l’archive avait réussi. | GitHub Actions avait bien créé l’archive du site, mais l’étape de déploiement a essayé de la récupérer avant qu’elle soit visible. Le journal indiquait qu’aucune archive `github-pages` n’avait été trouvée. | Le workflow attend que l’archive soit accessible avant de lancer le déploiement. Chaque tentative utilise aussi un nom d’archive distinct pour éviter les doublons en cas de relance. |
| Le site s’ouvrait, mais les tableaux étaient vides. | Le site avait été publié sans les deux fichiers JSON. Sur Debian, le service d’export et son minuteur n’étaient pas encore installés. Sans collecte, le navigateur n’avait aucune mesure à afficher. | On a cloné le dépôt sur la VM et installé le service et son minuteur. |
| Le premier export renvoyait `HTTP 401 Unauthorized`. | La VM atteignait bien Uptime Kuma, mais l’accès à `/metrics` exigeait une authentification. | On a configuré une clé Prometheus dédiée dans le fichier local `.env` de la VM. L’exporteur a alors pu lire les sondes et produire les fichiers JSON. |
| Les fichiers étaient générés sur Debian, mais n’arrivaient pas sur GitHub. | La VM pouvait lire le dépôt, mais GitHub lui demandait de s’authentifier pour envoyer ses nouveaux fichiers. Le service tourne automatiquement et ne peut pas répondre à une demande d’identifiant. | On a configuré une clé SSH de déploiement avec accès en écriture au seul dépôt `Projet_retard`. La clé privée reste sur la VM. Après l’envoi réussi, on a activé le minuteur. |

Le point qui prêtait le plus à confusion était qu’un **déploiement réussi** pouvait publier une page fonctionnelle avec **zéro donnée à afficher**. Le déploiement et l’export correspondent à deux étapes différentes. Relancer le workflow seul republie ce que le dépôt contient déjà.

## Où consulter les sondes

- **Dans GitHub Actions** — ouvrir [le workflow](https://github.com/alexderbes934-netizen/Projet_retard/actions/workflows/uptime-kuma-pages.yml), choisir une exécution, puis lire **État des sondes Uptime Kuma** dans **Summary**. Ce tableau montre les données associées à cette exécution.
- **Sur le site** — ouvrir [le tableau de bord GitHub Pages](https://alexderbes934-netizen.github.io/Projet_retard/) pour voir directement les sondes et leurs graphiques. La page cherche de nouvelles données toutes les minutes. La fraîcheur des données dépend de la dernière collecte et du dernier déploiement réussis.

Cliquer sur le fichier `uptime-kuma-pages.yml` ouvre son code. Le tableau est rendu sur la page du site ou dans le résumé d’une exécution, selon l’endroit où on le consulte.

## Si un tableau redevient vide ou si les données datent

1. **Vérifier la VM.** La commande `systemctl list-timers uptime-kuma-export.timer --no-pager` indique si une collecte est planifiée. Le journal de l’export se lit avec `journalctl -u uptime-kuma-export.service -n 50 --no-pager`.
2. **Vérifier le dépôt.** Dans [`site/data`](site/data), regarder si `latest.json` et `history.json` sont présents et si leur dernière mise à jour est récente. Une erreur `401` indique un problème d’accès aux métriques. Une erreur `git push` indique que les fichiers n’ont pas été envoyés à GitHub.
3. **Vérifier GitHub Actions.** Si les fichiers ont bien été envoyés, ouvrir la dernière exécution du workflow pour voir si le déploiement du site a réussi.

Le site est public. Les noms des sondes, leurs états et leurs temps de réponse y sont visibles. Le fichier `.env` et les clés privées restent sur la VM.
