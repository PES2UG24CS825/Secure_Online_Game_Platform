"""
Random Forest Training — Secure Online Gaming Platform
Correct SMOTE usage (NO data leakage)
"""

import pandas as pd
import numpy as np
import os
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, confusion_matrix
from imblearn.over_sampling import SMOTE

# ── Paths ───────────────────────────────────────────
BASE_DIR  = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "preprocessing", "processed_dataset.csv")
MODEL_PATH = os.path.join(BASE_DIR, "random_forest.pkl")
FEAT_PATH  = os.path.join(BASE_DIR, "features.pkl")

# ── Features ────────────────────────────────────────
FEATURES = [
    "Reaction_Time",
    "Accuracy",
    "Headshot_Ratio",
    "Fire_Rate",
    "Movement_Speed",
    "Aim_Smoothness",
    "KDR",
    "activity_intensity",
    "gameplay_pattern",
]

print("=" * 60)
print("   Random Forest Training (Correct SMOTE Version)")
print("=" * 60)

# ════════════════════════════════════════════════════
# 1. Load Dataset
# ════════════════════════════════════════════════════
df = pd.read_csv(DATA_PATH)

print(f"\nDataset Loaded: {len(df)} rows")
print(f"Normal  (0): {(df['Label'] == 0).sum()}")
print(f"Cheater (1): {(df['Label'] == 1).sum()}")

X = df[FEATURES].values
y = df["Label"].values

# ════════════════════════════════════════════════════
# 2. SPLIT FIRST (IMPORTANT)
# ════════════════════════════════════════════════════
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print(f"\nTrain size: {len(X_train)}")
print(f"Test size : {len(X_test)}")

# ════════════════════════════════════════════════════
# 3. APPLY SMOTE ONLY ON TRAIN DATA
# ════════════════════════════════════════════════════
smote = SMOTE(random_state=42)
X_train, y_train = smote.fit_resample(X_train, y_train)

print("\nAfter SMOTE (Train only):")
print(f"Normal  (0): {(y_train == 0).sum()}")
print(f"Cheater (1): {(y_train == 1).sum()}")

# ════════════════════════════════════════════════════
# 4. Train Random Forest
# ════════════════════════════════════════════════════
print("\nTraining model...")

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    min_samples_leaf=2,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("Training Completed ✅")

# ════════════════════════════════════════════════════
# 5. Evaluation (REALISTIC)
# ════════════════════════════════════════════════════
y_pred = model.predict(X_test)

print("\n=== Classification Report ===")
print(classification_report(y_test, y_pred, target_names=["Normal", "Cheater"]))

print("=== Confusion Matrix ===")
cm = confusion_matrix(y_test, y_pred)

print(f"True Normal  : {cm[0][0]}")
print(f"False Alarm  : {cm[0][1]}")
print(f"Missed Cheat : {cm[1][0]}")
print(f"True Cheater : {cm[1][1]}")

# Cross-validation
cv = cross_val_score(model, X, y, cv=5, scoring="f1")
print(f"\nCross-validation F1: {cv.mean():.4f} ± {cv.std():.4f}")

# ════════════════════════════════════════════════════
# 6. Feature Importance
# ════════════════════════════════════════════════════
print("\n=== Feature Importance ===")
for f, imp in sorted(zip(FEATURES, model.feature_importances_), key=lambda x: -x[1]):
    print(f"{f:<20} {imp:.4f}")

# ════════════════════════════════════════════════════
# 7. Save Model
# ════════════════════════════════════════════════════
joblib.dump(model, MODEL_PATH)
joblib.dump(FEATURES, FEAT_PATH)

print("\nModel Saved Successfully ✅")

# ════════════════════════════════════════════════════
# 8. Live Prediction Test
# ════════════════════════════════════════════════════
print("\n=== Live Prediction Test ===")

test_player = np.array([[0.32, 0.88, 0.55, 0.70, 0.62, 0.81, 2.1, 0.71, 0.78]])

pred = model.predict(test_player)[0]
prob = model.predict_proba(test_player)[0][1]

result = "Cheater" if pred == 1 else "Normal"

print(f"Prediction: {result}")
print(f"Cheating Probability: {prob:.4f}")