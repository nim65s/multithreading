# multithreading

Support du cours multithreading pour la promo 2026-2027 SRI de l’UPSSITECH

## Python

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
$ ./src/multithreading/task.py
temps: 0.14895070399961696
```

### Sub

On peut lancer task plusieurs fois dans des sous process:
```bash
$ ./src/multithreading/sub.py
temps: 1.7789775210003427
temps: 1.870503570999972
temps: 1.8818142270001772
temps: 1.9063458279997576
temps total: 2.1201269799994407, moyenne: 0.5300317449998602
````
