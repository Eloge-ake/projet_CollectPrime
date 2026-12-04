$ python -m profilage.benchmark_apres_solution

========== TEST DE PROFILAGE ==========

Nombre d'incidents : 100
---------------------------------------------
Recherche linéaire : 0.0172 ms
Recherche dictionnaire : 0.0011 ms
Accélération : 16.19 fois
Construction de l'index : 0.0295 ms
Filtrage : 0.0221 ms
Tri : 0.0285 ms
Statistiques : 0.0435 ms

Nombre d'incidents : 1000
---------------------------------------------
Recherche linéaire : 0.1148 ms
Recherche dictionnaire : 0.0007 ms
Accélération : 161.73 fois
Construction de l'index : 0.2149 ms
Filtrage : 0.0673 ms
Tri : 0.2173 ms
Statistiques : 0.7441 ms

Nombre d'incidents : 10000
---------------------------------------------
Recherche linéaire : 2.4222 ms
Recherche dictionnaire : 0.0019 ms
Accélération : 1295.29 fois
Construction de l'index : 4.0965 ms
Filtrage : 1.408 ms
Tri : 1.9905 ms
Statistiques : 3.8722 ms

Nombre d'incidents : 100000
---------------------------------------------
Recherche linéaire : 10.3559 ms
Recherche dictionnaire : 0.0019 ms
Accélération : 5537.92 fois
Construction de l'index : 33.985 ms
Filtrage : 8.6622 ms
Tri : 20.1512 ms
Statistiques : 46.4144 ms

========== FIN DU PROFILAGE ==========