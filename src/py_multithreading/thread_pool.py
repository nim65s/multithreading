#!/usr/bin/env python
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter

from multithreading.task import task


def thread_pool(count=16_000, size=2_000, debug=True):
    début = perf_counter()
    with ThreadPoolExecutor() as executor:
        for t in executor.map(task, [size] * count):
            if debug:
                print(f"task: {t}")

    fin = perf_counter()

    temps = fin - début

    if debug:
        print(f"temps total: {temps}, moyenne: {temps / count}")

    return temps


if __name__ == "__main__":
    thread_pool(count=256, debug=True)
