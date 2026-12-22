# Concurrency: the GIL limits CPU-bound threads; processes do not share it
import sys, time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def work(n):
    return sum(i * i for i in range(n))

if __name__ == "__main__":
    jobs = [3_000_000] * 4
    for name, pool in [("sequential", None), ("threads", ThreadPoolExecutor), ("processes", ProcessPoolExecutor)]:
        start = time.perf_counter()
        if pool is None:
            results = [work(n) for n in jobs]
        else:
            with pool(max_workers=4) as ex:
                results = list(ex.map(work, jobs))
        print(f"{name:<10} {time.perf_counter() - start:.2f} s")
    print("GIL enabled:", getattr(sys, "_is_gil_enabled", lambda: True)())
