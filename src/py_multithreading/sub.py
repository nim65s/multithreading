#!/usr/bin/env python
import subprocess
import time


def sub(count=4, debug=False):
    début = time.perf_counter()

    process = [
        subprocess.Popen("./src/py_multithreading/task.py") for _ in range(count)
    ]
    for p in process:
        p.wait()
    fin = time.perf_counter()

    temps = fin - début

    if debug:
        print(f"temps total: {temps}, moyenne: {temps / count}")

    return temps


if __name__ == "__main__":
    sub(count=32, debug=True)
