"""
Train Gaussian HMM on cheater gameplay sequences.
HMM learns the hidden state transitions in cheater behavior over time.
At prediction time: a high log-likelihood score = behaves like a cheater.
Saves: models/hmm.pkl, models/hmm_threshold.pkl
"""
import pandas as pd
import numpy as np
from hmmlearn.hmm import GaussianHMM
from sklearn.model_selection import train_test_split
import joblib, os

DATA_PATH = "cheating_detection_dataset.csv"
FEATURES  = ["Reaction_Time", "Accuracy", "Headshot_Ratio",
             "Fire_Rate", "Movement_Speed", "Aim_Smoothness", "KDR"]

os.makedirs("models", exist_ok=True)

# ── Load pre-fitted scaler ─────────────────────────────────────
scaler   = joblib.load("models/scaler.pkl")
df       = pd.read_csv(DATA_PATH)
X        = df[FEATURES].values
y        = df["Label"].values
X_scaled = scaler.transform(X)

# ── Separate cheaters and normals ─────────────────────────────
X_cheater = X_scaled[y == 1]   # 200 cheater samples
X_normal  = X_scaled[y == 0]   # 1000 normal samples
print(f"Cheater samples: {len(X_cheater)}, Normal samples: {len(X_normal)}")

# ── Train HMM on cheater data ──────────────────────────────────
# n_components: number of hidden states (3 = low/medium/high cheat intensity)
hmm = GaussianHMM(
    n_components    = 3,
    covariance_type = "diag",
    n_iter          = 200,
    random_state    = 42
)

# hmmlearn expects (n_samples, n_features) and lengths array
lengths = [1] * len(X_cheater)   # each row is its own sequence
hmm.fit(X_cheater, lengths)
print("HMM converged:", hmm.monitor_.converged)

# ── Compute log-likelihood scores ─────────────────────────────
def score_sample(model, x):
    try:
        return model.score(x.reshape(1, -1), lengths=[1])
    except Exception:
        return -999.0

cheater_scores = np.array([score_sample(hmm, x) for x in X_cheater])
normal_scores  = np.array([score_sample(hmm, x) for x in X_normal])

print(f"\nHMM log-likelihood scores:")
print(f"  Cheater → mean: {cheater_scores.mean():.2f}, std: {cheater_scores.std():.2f}")
print(f"  Normal  → mean: {normal_scores.mean():.2f},  std: {normal_scores.std():.2f}")

# ── Find optimal threshold (midpoint between distributions) ───
threshold = (cheater_scores.mean() + normal_scores.mean()) / 2
print(f"\nOptimal HMM threshold: {threshold:.4f}")
print("  score > threshold → behaves like cheater")

# ── Quick accuracy check ───────────────────────────────────────
all_scores = np.concatenate([cheater_scores, normal_scores])
all_labels = np.concatenate([np.ones(len(cheater_scores)),
                              np.zeros(len(normal_scores))])
preds = (all_scores > threshold).astype(int)
correct = (preds == all_labels).mean()
print(f"HMM threshold accuracy: {correct:.2%}")

# ── Save model + threshold ─────────────────────────────────────
joblib.dump(hmm,       "models/hmm.pkl")
joblib.dump(threshold, "models/hmm_threshold.pkl")
print("\nHMM saved → models/hmm.pkl")
print("Threshold saved → models/hmm_threshold.pkl")