import json
import sys


def main():
    with open("perf/baseline.json", encoding="utf-8") as f:
        baseline = json.load(f)["p95_ms"]
    with open("perf/current.json", encoding="utf-8") as f:
        current = json.load(f)["p95_ms"]

    if current > baseline * 1.10:
        pct = ((current - baseline) / baseline) * 100.0
        print(
            f"Performance gate FAILED: baseline p95={baseline:.4f}ms, "
            f"current p95={current:.4f}ms (+{pct:.2f}% > 10% limit)"
        )
        sys.exit(1)

    print(f"Performance OK (baseline={baseline:.4f}ms, current={current:.4f}ms)")


if __name__ == "__main__":
    main()
