#!/usr/bin/env python

"""
sous-module de benchmark
"""

import time

import numpy as np


def task(size=2_000, debug=False):
    """
    fonction qui prend du temps

    >>> task() < 0.5
    True
    >>> task(10_000) > 3.0
    True
    """
    a = np.random.rand(size, size)
    b = np.random.rand(size)

    début = time.perf_counter()
    np.linalg.solve(a, b)  # la vraie partie à mesurer
    fin = time.perf_counter()
    temps = fin - début

    if debug:
        print(f"temps: {temps}")

    return temps


if __name__ == "__main__":
    task(debug=True)
