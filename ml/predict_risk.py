import os
import subprocess
import sys

import joblib
import pandas as pd

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]


def diff_features(base):
    out = subprocess.run(
        ["git", "diff", "--numstat", f"{base}...HEAD"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    files_changed = 0
    lines_changed = 0
    deps_updated = 0
    for line in out.strip().splitlines():
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        added_str, deleted_str, path = parts[0], parts[1], parts[2]
        files_changed += 1
        added = 0 if added_str == "-" else int(added_str)
        deleted = 0 if deleted_str == "-" else int(deleted_str)
        lines_changed += added + deleted
        if os.path.basename(path) == "requirements.txt":
            deps_updated += added

    commits_out = subprocess.run(
        ["git", "rev-list", "--count", "--since=14 days ago", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    author_recent_commits = int(commits_out) if commits_out else 1
    test_duration_trend = round(min(0.75, (lines_changed / 1500.0) * 0.55), 4)

    return {
        "files_changed": files_changed,
        "lines_changed": lines_changed,
        "deps_updated": deps_updated,
        "test_duration_trend": test_duration_trend,
        "author_recent_commits": author_recent_commits,
    }


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    feats = diff_features(base)
    model = joblib.load("ml/model.joblib")
    X = pd.DataFrame([feats], columns=FEATURES)
    prob = float(model.predict_proba(X)[0, 1])

    if prob < 0.30:
        level = "LOW"
    elif prob < 0.60:
        level = "MEDIUM"
    else:
        level = "HIGH"

    if hasattr(model, "coef_"):
        contributions = {
            name: float(coef * feats[name])
            for name, coef in zip(FEATURES, model.coef_[0])
        }
    else:
        contributions = {
            name: float(imp * feats[name])
            for name, imp in zip(FEATURES, model.feature_importances_)
        }
    top_reasons = sorted(contributions.items(), key=lambda x: x[1], reverse=True)[:2]
    reason_lines = [f"- `{k}` = {feats[k]} (score: {v:.4f})" for k, v in top_reasons]

    print(f"Build risk: {level} ({prob:.4f})")
    print("Top reasons:")
    for line in reason_lines:
        print(line)

    comment = (
        f"<!-- risk-report -->\n"
        f"### AI Build Risk Report\n\n"
        f"**Build risk:** `{level}` (`{prob:.4f}`)\n\n"
        f"**Diff features:** `files_changed={feats['files_changed']}`, "
        f"`lines_changed={feats['lines_changed']}`, `deps_updated={feats['deps_updated']}`, "
        f"`test_duration_trend={feats['test_duration_trend']}`, "
        f"`author_recent_commits={feats['author_recent_commits']}`\n\n"
        f"**Top 2 risk drivers:**\n" + "\n".join(reason_lines) + "\n"
    )
    with open("risk_comment.md", "w", encoding="utf-8") as f:
        f.write(comment)
    with open("risk_level.txt", "w", encoding="utf-8") as f:
        f.write(f"{level}\n")

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as f:
            f.write(f"level={level}\n")


if __name__ == "__main__":
    main()
