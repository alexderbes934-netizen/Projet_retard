# Prévision des retards des bus à Aix–Marseille

**Projet data science Yboost · phase de cadrage**

Peut-on estimer le retard d’un bus avant son arrivée à un arrêt ? Le projet vise à mesurer ce que les horaires, l’historique de ponctualité et les informations de circulation disponibles au moment de la prévision apportent par rapport à une estimation simple.

## Périmètre et mesure du retard

- **Périmètre envisagé** — quelques lignes de bus du réseau Aix–Marseille, en priorité pendant les heures de pointe en semaine. Les lignes et la période seront fixées après vérification des données disponibles.
- **Unité d’observation** — le passage d’un bus à un arrêt sur une course donnée.
- **Cible principale** — l’écart en minutes entre l’arrivée observée et l’arrivée prévue. Si un bus prévu à 10 h 52 arrive à 10 h 55, son retard est de trois minutes.
- **Indicateur complémentaire** — la part des passages qui dépassent trois minutes de retard.

## Démarche prévue

1. **Collecter** les horaires et vérifier qu’un historique horodaté des passages observés existe pour les mêmes lignes.
2. **Explorer** la couverture des données et la distribution des retards par ligne, arrêt et heure.
3. **Comparer** une prévision de référence fondée sur les retards historiques à un modèle qui intègre d’autres informations disponibles avant l’arrivée.
4. **Évaluer** sur une période plus récente que celle utilisée pour entraîner le modèle, en mesurant l’erreur en minutes par ligne et par créneau.

Le dépôt contient le cadrage, le calendrier et la documentation technique. Les données de transport, le code d’analyse et les résultats du modèle sont à produire.

## Structure du dépôt

| Emplacement | Contenu |
| --- | --- |
| [Organisation](Organisation/) | Brainstorming et calendrier des huit séances, lisibles sur GitHub |
| [Données](data/) | Sources envisagées, données attendues et contrôles de qualité |
| [Protocole d’analyse](docs/protocole-analyse.md) | Méthode de comparaison et critères d’évaluation |
| [Infrastructure](infrastructure/) | Guides Debian, réseau et base de données MariaDB |
| [Supervision Uptime Kuma](06-uptime-kuma/) | Collecte et publication des métriques techniques du laboratoire |

Le tableau de bord Uptime Kuma présente l’état des services du laboratoire. Les mesures de ponctualité des bus seront traitées séparément. [Ouvrir le tableau de bord de supervision](https://alexderbes934-netizen.github.io/Projet_retard/)
