#!/usr/bin/env python
import threading
import time

from task import task


def thread(count=4, size=2_000, debug=False):
    début = time.perf_counter()

    threads = [threading.Thread(target=task, args=(size,)) for _ in range(count)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    fin = time.perf_counter()

    temps = fin - début

    if debug:
        print(f"temps total: {temps}, moyenne: {temps / count}")

    return temps


if __name__ == "__main__":
    thread(count=32, debug=True)
