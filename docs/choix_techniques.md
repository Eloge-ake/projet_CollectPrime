# HELP DESK - Choix techniques

## 1. Architecture

Structure du dépôt : `docs/`, `src/` (modules de l'application), `tests/` (tests pytest), `README.md`, `requirements.txt`.

Trois structures de données en mémoire, créées dans `src/main.py` et **passées en paramètres** aux fonctions (pas de variable globale) :

| Structure | Type | Contenu |
|---|---|---|
| `incidents` | `dict` | `{identifiant: incident}` |
| `file_attente` | `collections.deque` | identifiants des incidents en attente |
| `historique` | `list` | événements `{identifiant, operation, date, details}`, du plus ancien au plus récent |

Dépendances entre modules (sans cycle) :

```
main -> incidents, traitement, historique, statistiques
traitement -> incidents, historique
incidents -> historique
```

Les valeurs partagées sont définies une seule fois, dans le module qui en est responsable : `CATEGORIES`, `PRIORITES`, `STATUTS` dans `incidents.py` ; `TRANSITIONS` dans `traitement.py` ; `OPERATIONS` et le format de date dans `historique.py`.

## 2. Choix techniques et justifications

| Besoin | Choix | Justification | Alternative écartée |
|---|---|---|---|
| Retrouver un incident par identifiant (RG01, RG06) | `dict` | Accès et test d'existence en O(1) en moyenne ; l'unicité de la clé garantit RG01 | `list` : parcours en O(n) |
| Traiter dans l'ordre d'arrivée (RG08) | `deque` (`append` / `popleft`) | FIFO, retrait au début en O(1) | `list.pop(0)` : O(n) |
| Contenu de la file | identifiants, pas des copies | Le statut n'existe qu'à un seul endroit : pas d'incohérence possible | Stocker les incidents : risque de contradiction |
| Historique | `list` avec `append` | On consulte l'historique, on ne l'annule pas (le cahier ne demande pas d'annulation) | Pile (LIFO) : adaptée à l'annulation seulement |
| Valeurs autorisées | tuples et constantes nommées | Évite les valeurs écrites en dur (principe DRY) | Valeurs recopiées dans chaque module |
| Erreurs | `ValueError` avec message explicite | Convention unique, testable avec `pytest.raises` | Messages affichés dans la logique |
| Tri par priorité | `sorted(..., key=...)` | Tri stable : l'ordre d'arrivée est conservé à priorité égale | Réécrire un tri |
| Statistiques | un seul parcours des incidents | Les chiffres sont recalculés à partir de l'état réel (RG12) | Compteurs séparés à tenir à jour |

## 3. Conventions

- Clés des incidents sans accent (`identifiant`, `declarant`, `categorie`, `description`, `priorite`, `date_creation`, `statut`).
- Valeurs exactes avec accents et casse (`Résolu`, `Matériel`) : toujours utiliser les constantes, ne jamais les réécrire à la main.
- Imports absolus entre modules (`from src.incidents import ...`) ; l'application se lance avec `python -m src.main` depuis la racine.
- Seul `main.py` affiche et saisit ; les autres modules retournent des résultats ou lèvent des exceptions.
- Une violation de règle lève `ValueError` ; une file vide retourne `None` (RG09).

## 4. Décisions de conception (le cahier des charges ne les impose pas)

- Identifiant saisi par l'utilisateur.
- Transitions de statut autorisées : Nouveau vers En cours, En cours vers Résolu (modifiables dans `TRANSITIONS`).
- « En attente » signifie statut « Nouveau ».
- Au démarrage, la file contient les incidents « Nouveau » dans l'ordre ; l'historique contient un événement « Création » par incident.
- La file est FIFO stricte ; la priorité sert au tri et à l'affichage.
