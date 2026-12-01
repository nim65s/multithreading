#!/usr/bin/env python
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter

from multithreading.task import task


def sub_pool(count=16_000, size=2_000, debug=True):
    début = perf_counter()
    with ProcessPoolExecutor() as executor:
        for t in executor.map(task, [size] * count):
            if debug:
                print(f"task: {t}")
            if debug:
                print(f"task: {t}")

    fin = perf_counter()

    temps = fin - début

    if debug:
        print(f"temps total: {temps}, moyenne: {temps / count}")

    return temps


if __name__ == "__main__":
    sub_pool(count=32, debug=True)
