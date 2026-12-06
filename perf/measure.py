import json
import sys
import time
import tracemalloc

from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]


def main():
    for _ in range(5):
        parse_orders(SAMPLE)

    times_ms = []
    tracemalloc.start()
    tracemalloc.reset_peak()
    for _ in range(200):
        t0 = time.perf_counter()
        parse_orders(SAMPLE)
        t1 = time.perf_counter()
        times_ms.append((t1 - t0) * 1000.0)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    times_ms.sort()
    p95_ms = times_ms[int(0.95 * 200) - 1]
    p99_ms = times_ms[int(0.99 * 200) - 1]
    peak_mem_kb = peak_bytes / 1024.0

    payload = {
        "p95_ms": round(p95_ms, 4),
        "p99_ms": round(p99_ms, 4),
        "peak_mem_kb": round(peak_mem_kb, 2),
    }
    out_path = sys.argv[1]
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"Wrote {out_path}: {payload}")


if __name__ == "__main__":
    main()
