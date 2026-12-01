import time

import numpy as np


def task(size=2_000):
    a = np.random.rand(size, size)
    b = np.random.rand(size)
    start = time.perf_counter()
    x = np.linalg.solve(a, b)
    end = time.perf_counter()
    print(f"temps: {end - start}")
