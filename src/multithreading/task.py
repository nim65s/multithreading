"""
sous-module de benchmark
"""

import time

import numpy as np


def task(size=2_000, debug=False):
    """
    fonction qui prend du temps

    >>> task()
    0.1464240349996544
    >>> task(10_000)
    3.7239977340000223
    """
    a = np.random.rand(size, size)
    b = np.random.rand(size)

    début = time.perf_counter()
    x = np.linalg.solve(a, b)  # la vraie partie à mesurer
    fin = time.perf_counter()
    temps = fin - début

    if debug:
        print(f"temps: {temps}")

    return temps
