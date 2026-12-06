# Predictive Build Failure Model Comparison

Comparison of `LogisticRegression` and `RandomForestClassifier` on the stratified 75/25 split (`n = 600` builds, `random_state = 42`) before and after adding `test_duration_trend` and `author_recent_commits`.

| Model | Feature Set | Precision | Recall | False Alarm Rate |
| :--- | :--- | :---: | :---: | :---: |
| Logistic Regression | Before (3 features) | 0.6186 | 0.7792 | 0.5068 |
| Random Forest | Before (3 features) | 0.5730 | 0.6623 | 0.5205 |
| Logistic Regression | After (5 features) | 0.7529 | 0.8312 | 0.2877 |
| Random Forest | After (5 features) | 0.7848 | 0.8052 | 0.2329 |

**Model Selection:** I switched the saved model in `ml/train.py` from `LogisticRegression` to `RandomForestClassifier` because with the two new features it achieves the highest precision (`0.7848`) and lowest false alarm rate (`0.2329`), reducing unnecessary full-suite runs while maintaining strong recall (`0.8052`).
