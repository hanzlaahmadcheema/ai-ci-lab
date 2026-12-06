import pandas as pd

df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])
df["fail"] = (df["result"] == "fail").astype(int)

records = []
for test_name, grp in df.groupby("test"):
    flips = int(grp["fail"].diff().dropna().ne(0).sum())
    runs = len(grp)
    flip_rate = flips / (runs - 1) if runs > 1 else 0.0
    records.append({"test": test_name, "flips": flips, "runs": runs, "flip_rate": flip_rate})

ranked = pd.DataFrame(records).sort_values("flip_rate", ascending=False)
for _, row in ranked.iterrows():
    flips = int(row["flips"])
    total_transitions = int(row["runs"]) - 1
    print(f"{row['test']}: flip_rate={row['flip_rate']:.4f} ({flips}/{total_transitions} flips)")

quarantined = ranked[ranked["flip_rate"] >= 0.20]["test"].tolist()
with open("quarantine.txt", "w", encoding="utf-8") as f:
    for t in quarantined:
        f.write(f"{t}\n")
print(f"Quarantined ({len(quarantined)}): {quarantined}")
