import json
import sys
import time

from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]


def main():
    for _ in range(5):
        parse_orders(SAMPLE)

    times_ms = []
    for _ in range(200):
        t0 = time.perf_counter()
        parse_orders(SAMPLE)
        t1 = time.perf_counter()
        times_ms.append((t1 - t0) * 1000.0)

    times_ms.sort()
    p95_ms = times_ms[int(0.95 * 200) - 1]
    out_path = sys.argv[1]
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"p95_ms": round(p95_ms, 4)}, f, indent=2)
    print(f"Wrote {out_path}: p95_ms={p95_ms:.4f}")


if __name__ == "__main__":
    main()
