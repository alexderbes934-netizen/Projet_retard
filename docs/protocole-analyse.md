# Protocole d’analyse des retards

## Fixer le moment de la prévision

Choisir les lignes, les arrêts, la période et le moment auquel une estimation sera produite. Par exemple, une prévision faite dix minutes avant l’heure d’arrivée prévue peut utiliser le jour, l’heure et les événements déjà connus à cet instant. La cible sera calculée ensuite à partir de l’écart entre l’arrivée observée et l’arrivée prévue.

## Explorer les données

Mesurer la couverture par ligne, arrêt, jour et créneau. Comparer les retards médians, les retards importants et le taux de données manquantes entre périodes. Examiner les variations associées à la congestion, à la météo et aux incidents.

## Comparer les prévisions

Commencer avec une référence simple, par exemple le retard médian historique pour une ligne, un arrêt et un créneau. Comparer ensuite un modèle de régression qui utilise d’autres informations disponibles au moment de la prévision. Prévoir une valeur de repli quand un groupe contient trop peu de passages.

Séparer les dates dans l’ordre chronologique. Les périodes anciennes servent à l’entraînement, une période intermédiaire au réglage et la plus récente à l’évaluation finale. Calculer les statistiques historiques à partir de données antérieures à la période évaluée pour éviter d’utiliser des informations du futur.

## Présenter les résultats

Rapporter l’erreur absolue moyenne en minutes et la comparer à celle de la référence. Détailler l’erreur par ligne et aux heures de pointe. Pour la détection des retards de plus de trois minutes, indiquer combien d’alertes sont correctes et combien de retards ont été détectés. Préciser le nombre d’observations, la période testée et les limites de couverture.

Ce document décrit le protocole proposé. Aucun résultat de performance n’a encore été calculé dans le dépôt.
