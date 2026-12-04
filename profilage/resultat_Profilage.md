========== TEST DE PROFILAGE ==========

Nombre d'incidents : 100
Recherche : 0.0504 ms
Filtrage : 0.0199 ms
Tri : 0.0694 ms
Statistiques : 0.1315 ms

Nombre d'incidents : 1000
Recherche : 0.372 ms
Filtrage : 0.2414 ms
Tri : 0.9027 ms
Statistiques : 1.323 ms

Nombre d'incidents : 10000
Recherche : 7.3453 ms
Filtrage : 1.6478 ms
Tri : 3.4206 ms
Statistiques : 6.0157 ms

Nombre d'incidents : 100000
Recherche : 14.6609 ms
Filtrage : 9.4845 ms
Tri : 34.8528 ms
Statistiques : 51.5 ms

========== FIN DU PROFILAGE ==========


PROFILAGE APPROFONDI 

========== TEST DE PROFILAGE ==========

Nombre d'incidents : 100
Recherche : 0.1927 ms
Filtrage : 0.0282 ms
Tri : 0.2605 ms
Statistiques : 0.5369 ms

Nombre d'incidents : 1000
Recherche : 1.3038 ms
Filtrage : 0.1243 ms
Tri : 0.8388 ms
Statistiques : 2.389 ms

Nombre d'incidents : 10000
Recherche : 6.7508 ms
Filtrage : 0.739 ms
Tri : 5.6234 ms
Statistiques : 19.6312 ms

Nombre d'incidents : 100000
Recherche : 66.9405 ms
Filtrage : 9.7276 ms
Tri : 80.4807 ms
Statistiques : 167.322 ms

========== FIN DU PROFILAGE ==========
         6781052 function calls (6781010 primitive calls) in 4.047 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     23/1    0.000    0.000    4.070    4.070 {built-in method builtins.exec}
        1    0.001    0.001    4.069    4.069 <string>:1(<module>)
        1    0.000    0.000    4.069    4.069 <frozen runpy>:206(run_module)
        1    0.000    0.000    4.055    4.055 <frozen runpy>:65(_run_code)
        1    0.018    0.018    4.055    4.055 benchmark.py:1(<module>)
        1    0.002    0.002    4.002    4.002 benchmark.py:33(lancer_profilage)
       16    0.000    0.000    3.636    0.227 benchmark.py:28(mesurer_performance)
       16    0.000    0.000    3.636    0.227 timeit.py:231(timeit)
       16    0.000    0.000    3.629    0.227 timeit.py:163(timeit)
       40    0.000    0.000    1.899    0.047 benchmark.py:57(<lambda>)
       40    0.001    0.000    1.899    0.047 statistiques.py:4(calculer_statistiques)
      160    0.942    0.006    1.898    0.012 {built-in method builtins.sum}
        1    0.000    0.000    1.673    1.673 <timeit-src>:2(inner)
       40    0.000    0.000    0.853    0.021 benchmark.py:54(<lambda>)
       40    0.000    0.000    0.853    0.021 incidents.py:77(trier_par_priorite)
       40    0.561    0.014    0.853    0.021 {built-in method builtins.sorted}
       40    0.000    0.000    0.752    0.019 benchmark.py:44(<lambda>)
       40    0.000    0.000    0.751    0.019 incidents.py:34(rechercher_incident)
       80    0.444    0.006    0.751    0.009 incidents.py:36(<genexpr>)
       40    0.000    0.000    0.751    0.019 {built-in method builtins.next}
        4    0.324    0.081    0.358    0.090 benchmark.py:11(generer_incidents)
  1111040    0.307    0.000    0.307    0.000 {method 'upper' of 'str' objects}
  1111000    0.292    0.000    0.292    0.000 incidents.py:78(<lambda>)
  1111040    0.247    0.000    0.247    0.000 statistiques.py:10(<genexpr>)
  1111040    0.239    0.000    0.239    0.000 statistiques.py:8(<genexpr>)
  1111040    0.238    0.000    0.238    0.000 statistiques.py:7(<genexpr>)
  1111040    0.233    0.000    0.233    0.000 statistiques.py:9(<genexpr>)
       40    0.000    0.000    0.103    0.003 benchmark.py:49(<lambda>)
       40    0.102    0.003    0.102    0.003 incidents.py:71(filtrer_par_statut)
      8/4    0.000    0.000    0.042    0.010 <frozen importlib._bootstrap>:1360(_find_and_load)
      8/4    0.000    0.000    0.040    0.010 <frozen importlib._bootstrap>:1308(_find_and_load_unlocked)
   111217    0.034    0.000    0.034    0.000 {method 'append' of 'list' objects}
      8/5    0.000    0.000    0.028    0.006 <frozen importlib._bootstrap>:914(_load_unlocked)
      5/4    0.000    0.000    0.028    0.007 <frozen importlib._bootstrap_external>:753(exec_module)
        6    0.000    0.000    0.027    0.005 <frozen importlib._bootstrap_external>:826(get_code)
    18/10    0.000    0.000    0.020    0.002 <frozen importlib._bootstrap>:483(_call_with_frames_removed)
        9    0.000    0.000    0.016    0.002 <frozen importlib._bootstrap>:1243(_find_spec)
       33    0.015    0.000    0.015    0.000 {built-in method builtins.compile}
        7    0.000    0.000    0.015    0.002 <frozen importlib._bootstrap_external>:1284(find_spec)
        7    0.000    0.000    0.015    0.002 <frozen importlib._bootstrap_external>:1255(_get_spec)
        1    0.002    0.002    0.014    0.014 <frozen runpy>:105(_get_module_details)
        7    0.000    0.000    0.013    0.002 <frozen importlib._bootstrap_external>:947(get_data)
       16    0.001    0.000    0.013    0.001 <frozen importlib._bootstrap_external>:1357(find_spec)
        7    0.011    0.002    0.011    0.002 {built-in method _io.open_code}
        3    0.000    0.000    0.011    0.004 {built-in method builtins.__import__}
       42    0.000    0.000    0.011    0.000 <frozen importlib._bootstrap_external>:145(_path_stat)
       42    0.011    0.000    0.011    0.000 {built-in method nt.stat}
        1    0.000    0.000    0.009    0.009 <frozen importlib._bootstrap_external>:818(source_to_code)
       16    0.000    0.000    0.007    0.000 timeit.py:101(__init__)
       22    0.006    0.000    0.006    0.000 {built-in method builtins.print}
        1    0.000    0.000    0.005    0.005 incidents.py:1(<module>)
       17    0.000    0.000    0.004    0.000 <frozen importlib._bootstrap_external>:155(_path_is_mode_type)
       13    0.000    0.000    0.003    0.000 <frozen importlib._bootstrap_external>:164(_path_isfile)
       87    0.002    0.000    0.003    0.000 <frozen importlib._bootstrap_external>:101(_path_join)
        1    0.000    0.000    0.002    0.002 <frozen importlib.util>:69(find_spec)
        8    0.001    0.000    0.002    0.000 <frozen importlib._bootstrap>:419(__enter__)
       19    0.000    0.000    0.002    0.000 <frozen importlib._bootstrap_external>:1233(_path_importer_cache)
        2    0.000    0.000    0.002    0.001 <frozen importlib._bootstrap_external>:1220(_path_hooks)
        6    0.000    0.000    0.002    0.000 <frozen importlib._bootstrap_external>:966(path_stats)
        1    0.000    0.000    0.001    0.001 <frozen importlib._bootstrap_external>:971(_cache_bytecode)
        2    0.000    0.000    0.001    0.001 <frozen importlib._bootstrap_external>:1408(_fill_cache)
       12    0.000    0.000    0.001    0.000 <frozen importlib._bootstrap_external>:239(cache_from_source)
        1    0.000    0.000    0.001    0.001 <frozen importlib._bootstrap_external>:976(set_data)
        4    0.000    0.000    0.001    0.000 <frozen importlib._bootstrap_external>:169(_path_isdir)
        8    0.000    0.000    0.001    0.000 <frozen importlib._bootstrap>:809(module_from_spec)
        6    0.001    0.000    0.001    0.000 {method 'read' of '_io.BufferedReader' objects}
        2    0.001    0.000    0.001    0.000 {built-in method nt.listdir}
        1    0.000    0.000    0.001    0.001 <frozen importlib._bootstrap_external>:200(_write_atomic)
        2    0.000    0.000    0.001    0.000 <frozen importlib._bootstrap_external>:1449(path_hook_for_FileFinder)
        8    0.000    0.000    0.001    0.000 <frozen importlib._bootstrap>:736(_init_module_attrs)
        1    0.001    0.001    0.001    0.001 {built-in method nt.open}
        2    0.000    0.000    0.001    0.000 <frozen zipimport>:67(__init__)
        8    0.000    0.000    0.001    0.000 <frozen importlib._bootstrap>:304(acquire)
       11    0.000    0.000    0.001    0.000 <frozen importlib._bootstrap>:635(cached)
        6    0.000    0.000    0.001    0.000 <frozen importlib._bootstrap_external>:369(_get_cached)
        1    0.000    0.000    0.001    0.001 timeit.py:1(<module>)
        5    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:509(_compile_bytecode)
        1    0.000    0.000    0.000    0.000 datetime.py:1(<module>)
        6    0.000    0.000    0.000    0.000 {method '__exit__' of '_io._IOBase' objects}
        5    0.000    0.000    0.000    0.000 {built-in method marshal.loads}
        6    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1352(_get_spec)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:522(_code_to_timestamp_pyc)
       13    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:137(_path_split)
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:162(__enter__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:381(_calc_mode)
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:429(_get_module_lock)
        6    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:560(spec_from_file_location)
      299    0.000    0.000    0.000    0.000 {method 'endswith' of 'str' objects}
        1    0.000    0.000    0.000    0.000 {built-in method marshal.dumps}
      273    0.000    0.000    0.000    0.000 {method 'rstrip' of 'str' objects}
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:124(setdefault)
      267    0.000    0.000    0.000    0.000 {built-in method builtins.len}
       13    0.000    0.000    0.000    0.000 {built-in method builtins.max}
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:190(_path_abspath)
      200    0.000    0.000    0.000    0.000 {method 'startswith' of 'str' objects}
       16    0.000    0.000    0.000    0.000 {built-in method builtins.round}
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:177(_path_isabs)
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:423(__exit__)
        9    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:985(find_spec)
       16    0.000    0.000    0.000    0.000 {method 'format' of 'str' objects}
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1331(__init__)
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:372(release)
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:992(create_module)
       99    0.000    0.000    0.000    0.000 {method 'join' of 'str' objects}
       39    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:139(<genexpr>)
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1000(exec_module)
        5    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:424(_classify_pyc)
        2    0.000    0.000    0.000    0.000 {built-in method _imp.exec_builtin}
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:74(__new__)
       49    0.000    0.000    0.000    0.000 {method 'rpartition' of 'str' objects}
       16    0.000    0.000    0.000    0.000 timeit.py:78(reindent)
       15    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:89(_unpack_uint32)
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:82(remove)
        5    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:457(_validate_timestamp_pyc)
        2    0.000    0.000    0.000    0.000 {built-in method _imp.create_builtin}
        1    0.000    0.000    0.000    0.000 {built-in method builtins.__build_class__}
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:448(cb)
       86    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:494(_verbose_message)
       66    0.000    0.000    0.000    0.000 {built-in method builtins.isinstance}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
        7    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1131(find_spec)
        9    0.000    0.000    0.000    0.000 {built-in method _imp.is_builtin}
       23    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1229(__exit__)
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:665(spec_from_loader)
       23    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1225(__enter__)
       46    0.000    0.000    0.000    0.000 {built-in method builtins.getattr}
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:232(__init__)
        8    0.000    0.000    0.000    0.000 {built-in method nt._path_splitroot}
        7    0.000    0.000    0.000    0.000 {method 'extend' of 'list' objects}
       16    0.000    0.000    0.000    0.000 {built-in method gc.isenabled}
       16    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:67(_relax_case)
       29    0.000    0.000    0.000    0.000 {method 'get' of 'dict' objects}
        6    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:401(_check_name_wrapper)
       26    0.000    0.000    0.000    0.000 {method 'replace' of 'str' objects}
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:79(__init__)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1096(__init__)
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1113(_get_parent_path)
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:173(__exit__)
       19    0.000    0.000    0.000    0.000 {built-in method builtins.hasattr}
       39    0.000    0.000    0.000    0.000 {built-in method _imp.release_lock}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1131(__iter__)
        5    0.000    0.000    0.000    0.000 {built-in method _imp._fix_co_filename}
        6    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:48(_new_module)
        9    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:648(parent)
       32    0.000    0.000    0.000    0.000 {built-in method time.perf_counter}
       39    0.000    0.000    0.000    0.000 {built-in method _imp.acquire_lock}
       40    0.000    0.000    0.000    0.000 {method 'strip' of 'str' objects}
       26    0.000    0.000    0.000    0.000 {method 'rfind' of 'str' objects}
       16    0.000    0.000    0.000    0.000 {method '__enter__' of '_thread.RLock' objects}
        4    0.000    0.000    0.000    0.000 {method 'extend' of 'bytearray' objects}
        3    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:79(_pack_uint32)
       16    0.000    0.000    0.000    0.000 {method '__exit__' of '_thread.RLock' objects}
       15    0.000    0.000    0.000    0.000 {built-in method from_bytes}
       16    0.000    0.000    0.000    0.000 {built-in method builtins.globals}
        9    0.000    0.000    0.000    0.000 {built-in method __new__ of type object at 0x00007FFC1FDEAD90}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1117(_recalculate)
       20    0.000    0.000    0.000    0.000 {method 'lower' of 'str' objects}
       18    0.000    0.000    0.000    0.000 {built-in method nt.fspath}
       10    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:602(__init__)
       16    0.000    0.000    0.000    0.000 {built-in method _thread.get_ident}
        6    0.000    0.000    0.000    0.000 {method '__enter__' of '_io._IOBase' objects}
       11    0.000    0.000    0.000    0.000 {method 'partition' of 'str' objects}
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:504(_requires_builtin_wrapper)
        7    0.000    0.000    0.000    0.000 {built-in method _imp.find_frozen}
        8    0.000    0.000    0.000    0.000 {method 'pop' of 'dict' objects}
        8    0.000    0.000    0.000    0.000 {method 'remove' of 'list' objects}
       16    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1337(<genexpr>)
       11    0.000    0.000    0.000    0.000 {method 'add' of 'set' objects}
        8    0.000    0.000    0.000    0.000 {built-in method _weakref._remove_dead_weakref}
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1103(_find_parent_path_names)
       10    0.000    0.000    0.000    0.000 {method 'pop' of 'list' objects}
       16    0.000    0.000    0.000    0.000 {built-in method gc.enable}
       16    0.000    0.000    0.000    0.000 {built-in method builtins.callable}
        1    0.000    0.000    0.000    0.000 timeit.py:83(Timer)
        8    0.000    0.000    0.000    0.000 {built-in method _thread.allocate_lock}
       16    0.000    0.000    0.000    0.000 {built-in method gc.disable}
        2    0.000    0.000    0.000    0.000 {built-in method builtins.setattr}
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:158(__init__)
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:415(__init__)
        6    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:917(__init__)
        8    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:656(has_location)
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1409(_handle_fromlist)
        1    0.000    0.000    0.000    0.000 {method 'update' of 'dict' objects}
        3    0.000    0.000    0.000    0.000 {method 'to_bytes' of 'int' objects}
        6    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:942(get_filename)
        1    0.000    0.000    0.000    0.000 statistiques.py:1(<module>)
        5    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:750(create_module)
        1    0.000    0.000    0.000    0.000 {built-in method builtins.id}
        1    0.000    0.000    0.000    0.000 {built-in method builtins.issubclass}
        1    0.000    0.000    0.000    0.000 __init__.py:1(<module>)
        1    0.000    0.000    0.000    0.000 <timeit-src>:1(<module>)
        2    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap>:1017(is_package)
        1    0.000    0.000    0.000    0.000 {built-in method builtins.iter}
        1    0.000    0.000    0.000    0.000 <frozen importlib._bootstrap_external>:1172(exec_module)