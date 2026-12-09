# Données de ponctualité

La collecte des données de transport reste à faire. Le projet a besoin d’horaires théoriques et d’observations historiques des passages.

| Donnée recherchée | Utilisation | Vérification |
| --- | --- | --- |
| Horaires théoriques (GTFS) | Identifier les lignes, courses, arrêts et heures prévues | Vérifier les dates de validité et conserver la version du planning utilisée |
| Passages réellement observés | Calculer le retard en minutes | Vérifier la période couverte et distinguer un passage mesuré d’une estimation du temps réel |
| Circulation, météo ou perturbations | Tester si ces informations améliorent la prévision | Vérifier que les observations sont disponibles avant le moment de prévision |

Le portail [transport.data.gouv.fr](https://transport.data.gouv.fr/) est un point de départ pour rechercher les horaires et les flux de transport. Pour chaque source retenue, documenter son producteur, son lien, sa licence, sa période de couverture et sa date de récupération.

## Table d’analyse envisagée

Une ligne représentera un passage à un arrêt. Elle contiendra la date de service, les identifiants de ligne, de course et d’arrêt, l’heure prévue, l’heure observée et le retard calculé. La position de l’arrêt dans la course aide à distinguer les passages répétés au même arrêt.

Avant l’analyse, contrôler les doublons, les heures après minuit, les journées manquantes et la part des passages qu’on arrive à rapprocher des horaires. Un passage sans observation reste manquant. Les avances peuvent être conservées comme valeurs négatives si la source permet de les mesurer.
