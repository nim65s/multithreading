# multithreading

Support du cours multithreading pour la promo 2026-2027 SRI de l’UPSSITECH

## Python: threads & process

### Task

Définition d’une tâche qui prend du temps:

```python
>>> from multithreading.task import task
>>> task()
0.14431155500005843
```
Il faut 0.14s pour inverser une matrice carrée de taille 2 000

On peut aussi le lancer directement:
```bash
$ ./src/py_multithreading/task.py
temps: 0.14895070399961696
```

### Sub

On peut lancer task plusieurs fois dans des sous process:
```bash
$ ./src/py_multithreading/sub.py
temps: 1.7789775210003427
temps: 1.870503570999972
temps: 1.8818142270001772
temps: 1.9063458279997576
temps total: 2.1201269799994407, moyenne: 0.5300317449998602
````

### Sub pool

Plutôt que de perdre du temps à lancer les process un par un, on peut utiliser un pool:
```bash
$ ./src/py_multithreading/sub_pool.py
task: 0.5423580690001018
task: 0.5423580690001018
[…]
task: 0.4731010470000001
temps total: 1.3400700170000164, moyenne: 0.04187718803125051
```

### Threads

Au lieu de lancer des process, on peut aussi lancer des threads
```bash
$ ./src/py_multithreading/thread.py
temps total: 1.7289205999998103, moyenne: 0.05402876874999407
```

### Thread pool

Et bien sûr, ça marche aussi en pool:
```bash
$ ./src/py_multithreading/thread_pool.py
temps total: 9.551664174000052, moyenne: 0.037311188179687704
```

### Conclusion

Les threads vont plus vite ici que les process, mais globalement les pool sont meilleur

## Python: async

### Web

```bash
$ ./src/py_multithreading/async_web.py
temps: 20.29312855399985, moyenne: 0.614943289515147
$ ./src/py_multithreading/async_web.py
temps: 17.490687114999673, moyenne: 0.5300208216666568
```
