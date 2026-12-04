# Choix techniques — HELP DESK

## Langage et lancement
Le langage retenu est Python 3. L'application fonctionne dans le terminal et se lance depuis la racine du dépôt avec `python -m src.main`.

## Architecture modulaire
- `main.py` : menu, interactions et orchestration.
- `incidents.py` : validation, création, consultation, recherche, filtre, tri et changement de statut.
- `traitement.py` : file FIFO, prise en charge et résolution.
- `historique.py` : journalisation et consultation des opérations.
- `statistiques.py` : calcul et affichage des indicateurs.
- `donnees_initiales.py` : incidents fournis pour les essais et la démonstration.

## Structures de données
- Liste de dictionnaires pour les incidents : représentation lisible des sept champs et parcours simple.
- `collections.deque` pour la file FIFO : ajout en fin et retrait en tête.
- Liste de dictionnaires pour l'historique : conserve l'ordre des opérations.
- Dictionnaire pour les cinq statistiques : accès explicite à chaque indicateur.

## Validation et gestion des erreurs
Les champs obligatoires, l'unicité de l'identifiant, les valeurs autorisées et le format de date sont contrôlés avant l'ajout. Les erreurs fonctionnelles utilisent `ValueError`, interceptée par le menu afin de poursuivre l'exécution.

## Tests et performance
Les tests pytest couvrent les créations valides et invalides, les doublons, la consultation, la recherche, le filtre, le tri, la file FIFO, la file vide, la prise en charge, la résolution, l'historique et les statistiques. Une étude de performance peut mesurer la recherche dans des listes de tailles croissantes avec `timeit`. Un index par identifiant pourrait être ajouté si le volume de données l'exige.

## Limites
Les données sont conservées en mémoire et disparaissent à la fermeture. Aucune base de données ni interface graphique n'est prévue dans cette première version.

## Situation d'exception 
on souhaite augmenter le nombre de demande des incidents. le traitement des incidents devient lent proposer une solution efficace sans modifier les fonctionnements

## Solution 
L'augmentation du nombre d'incidents peut entraîner une baisse des performances de l'application. Pour résoudre ce problème, nous proposons d'utiliser un dictionnaire pour accélérer la recherche des incidents et une file deque pour optimiser leur traitement. Ces optimisations permettent de réduire les temps d'exécution tout en conservant les fonctionnalités et les règles de gestion existantes.