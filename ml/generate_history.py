import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600
df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
})

score = (
    0.04 * df["files_changed"]
    + 0.0015 * df["lines_changed"]
    + 0.25 * df["deps_updated"]
    - 3.2
    + rng.normal(0, 0.25, n)
)
probability = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < probability).astype(int)
df.to_csv("ml/build_history.csv", index=False)

test_chances = {
    "test_parse_orders": 0.0,
    "test_order_total": 0.0,
    "test_bad_line_raises": 0.0,
    "test_async_checkout": 0.35,
    "test_cache_eviction": 0.42,
}
rows = []
for test_name, p_fail in test_chances.items():
    for run_idx in range(1, 21):
        result = "fail" if rng.random() < p_fail else "pass"
        rows.append({"test": test_name, "run": run_idx, "result": result})

pd.DataFrame(rows).to_csv("ml/test_runs.csv", index=False)
print(
    f"Generated {len(df)} builds (failure rate: {df['failed'].mean():.2%}) "
    f"and {len(rows)} test runs."
)
