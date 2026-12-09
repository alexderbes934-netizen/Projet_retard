# Organisation du projet Yboost

## Brainstorming

faire une pipeline

Dans quelle mesure les retards récurrents sur le réseau Aix-Marseille des peuvent-ils être prédits à partir de l'historique des causes de perturbation sur [période définie], et avec quel niveau de fiabilité ?

### Contexte et causes de perturbation

#### 1. Les contraintes géographiques et routières (Le facteur local majeur)

L'effet "Entonnoir" et les axes autoroutiers : Le réseau repose énormément sur les bus et cars interurbains (notamment la ligne 50 Aix-Marseille). Les accidents ou bouchons sur l'A7, l'A51 et l'A50 paralysent instantanément les liaisons, car peu de voies sont en site propre.

La topographie urbaine : Les rues étroites du centre historique d'Aix-en-Provence et les axes très denses de Marseille (Canebière, Prado, Castellane) créent des goulots d'étranglement au moindre véhicule mal garé ou livraison.

#### 2. Les variations temporelles et saisonnières

Les pendulaires (Heures de pointe) : Saturation massive entre 7h30-9h30 et 16h30-19h00, amplifiée par les flux étudiants (campus d'Aix et de Luminy) et les zones d'activités (La Duranne, Les Milles, Euroméditerranée).

La saisonnalité touristique et événementielle :

Été : Afflux massif vers les gares (Marseille Saint-Charles, Aix TGV), les plages et les calanques.

Grands événements : Matchs au stade Vélodrome (soirs de match = paralysie du sud de Marseille), festivals d'été à Aix.

#### 3. Les aléas climatiques méditerranéens

Les épisodes méditerranéens / cévenols : Les pluies brèves mais très intenses provoquent des inondations localisées, des chaussées glissantes et un report massif des automobilistes vers les transports en commun (effet double : trafic bloqué + rames saturées).

Les fortes chaleurs : Surchauffe des équipements ferroviaires (dilatation des rails sur les lignes TER PACA) ou pannes de climatisation nécessitant le retrait de véhicules.

#### 4. Les aléas d'exploitation et incidents techniques

Incidents voyageurs et sécurité : Malaises voyageurs (très fréquents en heure de pointe dans le métro marseillais), bagages abandonnés en gare Saint-Charles ou déclenchements d'alarmes.

Infrastructure et matériel : Travaux de modernisation (extensions du tramway à Marseille, travaux sur le BHNS Aixpress), pannes de signalisation ou mouvements sociaux locaux.

- I. Collecte et diagnostic des données de ponctualité (GTFS / temps réel) sur le réseau Aix-Marseille

- II. Impact des causes de perturbation sur la ponctualité : analyse de la congestion routière, des aléas climatiques et des incidents d'exploitation

- III. Modélisation prédictive des retards récurrents : entraînement des algorithmes, évaluation de la fiabilité et limites de l'outil

### Comment prévoir le retard d’un transport en commun ?

Retard, c’est quoi ? L'écart entre l'heure prévue et l'heure réelle. Exemple : prévu à 10h52, arrivé à 10h55 = 3 minutes de retard.

Prévoir ? Regarder ce qui cause ce retard : la circulation, l’heure du départ, le jour où le monde est à l'arrêt.

Spécifique : Estimer le retard des bus sur quelques lignes principales selon l'heure, le jour et la circulation. Pour un projet data science, il faut nommer le périmètre : quel réseau (Métropole Aix-Marseille), quelles données, quelle période.

Mesurable : Calculer l'écart en minutes (Heure Réelle-Heure Prévue) et repérer les retards de plus de 3 minutes.

Atteignable : Faisable à 3 sans budget avec des données publiques gratuites (transport.data.gouv.fr) et Python.

Réaliste : Utile au quotidien pour mieux anticiper ses trajets et repérer les lignes qui bloquent.

Temporellement défini : Cibler les heures de pointe en semaine (7h30–9h30 et 17h–19h) sur la période du projet Yboost.

## Planning des séances

| Séance | Date | Matin | Après-midi |
| --- | --- | --- | --- |
| 1 | 9 décembre 2026 | 08 h 30 – 12 h | 13 h 30 – 17 h |
| 2 | 6 janvier 2027 | 08 h 30 – 12 h | 13 h 30 – 17 h |
| 3 | 13 janvier 2027 | 08 h 30 – 12 h | 13 h 30 – 17 h |
| 4 | 27 janvier 2027 | 08 h 30 – 12 h | 13 h 30 – 17 h |
| 5 | 24 février 2027 | 08 h 30 – 12 h | 13 h 30 – 17 h |
| 6 | 10 mars 2027 | 08 h 30 – 12 h | 13 h 30 – 17 h |
| 7 | 31 mars 2027 | 08 h 30 – 12 h | 13 h 30 – 17 h |
| 8 | 21 avril 2027 | 08 h 30 – 12 h | 13 h 30 – 17 h |

### Tâches renseignées dans le planning

| Tâche | Responsable | Durée | Début | Fin |
| --- | --- | --- | --- | --- |
| Chercher un sujet pour le projet | Équipe | 1 h | 9 décembre 2026 | 9 décembre 2026 |
| Brainstorming | Équipe | 20 min | 9 décembre 2026 | 9 décembre 2026 |

Les autres tâches ne sont pas encore renseignées dans le planning source.
