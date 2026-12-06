import json
import os
import sys


def main():
    with open("perf/baseline.json", encoding="utf-8") as f:
        base = json.load(f)
    with open("perf/current.json", encoding="utf-8") as f:
        curr = json.load(f)

    limits = {
        "p95_ms": float(os.environ.get("PERF_MAX_P95_PCT", "10")),
        "p99_ms": float(os.environ.get("PERF_MAX_P99_PCT", "20")),
        "peak_mem_kb": float(os.environ.get("PERF_MAX_MEM_PCT", "15")),
    }

    failures = []
    for metric, max_pct in limits.items():
        b_val = base[metric]
        c_val = curr[metric]
        pct = ((c_val - b_val) / b_val) * 100.0 if b_val > 0 else 0.0
        print(f"{metric}: baseline={b_val}, current={c_val} ({pct:+.2f}%, limit=+{max_pct:.1f}%)")
        if c_val > b_val * (1.0 + max_pct / 100.0):
            failures.append(f"{metric} +{pct:.2f}% > +{max_pct:.1f}%")

    if failures:
        print("Performance gate FAILED: " + "; ".join(failures))
        sys.exit(1)

    print("Performance OK")


if __name__ == "__main__":
    main()
