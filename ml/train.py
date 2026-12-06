import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split

FEATURES = [
    "files_changed",
    "lines_changed",
    "deps_updated",
    "test_duration_trend",
    "author_recent_commits",
]
df = pd.read_csv("ml/build_history.csv")

X = df[FEATURES]
y = df["failed"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)

models = {
    "logreg": LogisticRegression(max_iter=5000, random_state=42),
    "forest": RandomForestClassifier(random_state=42),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    prec = precision_score(y_test, pred, zero_division=0)
    rec = recall_score(y_test, pred, zero_division=0)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    far = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    print(f"{name}: precision={prec:.4f}, recall={rec:.4f}, false_alarm_rate={far:.4f}")

joblib.dump(models["forest"], "ml/model.joblib")
print("Saved forest model to ml/model.joblib")
