import matplotlib
matplotlib.use('Agg')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
import os

# ─────────────────────────────────────────────
# ✅ PATH FIX (VERY IMPORTANT)
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(BASE_DIR, "cheating_detection_dataset.csv")
OUTPUT_DATA_PATH = os.path.join(BASE_DIR, "processed_dataset.csv")

# ─────────────────────────────────────────────
# 🔹 Step 1: Load Dataset
# ─────────────────────────────────────────────
print("Loading dataset from:", DATA_PATH)

df = pd.read_csv(DATA_PATH)

print("Original Dataset:\n", df.head())

# ─────────────────────────────────────────────
# 🔹 Step 2: Data Cleaning
# ─────────────────────────────────────────────
df = df.dropna()
df = df.drop_duplicates()

# ─────────────────────────────────────────────
# 🔹 Step 3: Feature Engineering
# ─────────────────────────────────────────────

# Activity Intensity
df['activity_intensity'] = (
    df['Fire_Rate'] +
    df['Movement_Speed'] +
    df['Aim_Smoothness']
) / 3

# Gameplay Pattern
df['gameplay_pattern'] = (
    df['Accuracy'] * 0.4 +
    df['Headshot_Ratio'] * 0.3 +
    df['Aim_Smoothness'] * 0.3
)

# ─────────────────────────────────────────────
# 🔥 Step 4: Add Realistic Data
# ─────────────────────────────────────────────

# Add noise
for col in ['Accuracy', 'Headshot_Ratio', 'Aim_Smoothness']:
    df[col] += np.random.normal(0, 0.05, len(df))

# Create overlap
mask = np.random.rand(len(df)) < 0.1
df.loc[mask, 'Accuracy'] *= 0.85

# Mislabel some data
flip = np.random.rand(len(df)) < 0.05
df.loc[flip, 'Label'] = 1 - df.loc[flip, 'Label']

# ─────────────────────────────────────────────
# 🔹 Step 5: Normalization
# ─────────────────────────────────────────────
scaler = MinMaxScaler()

columns_to_scale = [
    'Reaction_Time',
    'Accuracy',
    'Headshot_Ratio',
    'Fire_Rate',
    'Movement_Speed',
    'Aim_Smoothness',
    'KDR',
    'activity_intensity',
    'gameplay_pattern'
]

df[columns_to_scale] = scaler.fit_transform(df[columns_to_scale])

# Clip values
for col in columns_to_scale:
    df[col] = df[col].clip(0, 1)

# Rounding
df[columns_to_scale] = df[columns_to_scale].round(5)

# ─────────────────────────────────────────────
# 🔹 Step 6: Save Processed Dataset
# ─────────────────────────────────────────────
df.to_csv(OUTPUT_DATA_PATH, index=False)

print("\nProcessed Dataset saved at:", OUTPUT_DATA_PATH)

# ─────────────────────────────────────────────
# 🔹 Step 7: Visualization (Saved in same folder)
# ─────────────────────────────────────────────

# Accuracy Distribution
plt.figure()
df['Accuracy'].hist()
plt.title("Accuracy Distribution")
plt.xlabel("Accuracy")
plt.ylabel("Frequency")
plt.savefig(os.path.join(BASE_DIR, "accuracy.png"))
plt.close()

# KDR vs Accuracy
plt.figure()
plt.scatter(df['KDR'], df['Accuracy'])
plt.title("KDR vs Accuracy")
plt.xlabel("KDR")
plt.ylabel("Accuracy")
plt.savefig(os.path.join(BASE_DIR, "kdr_vs_accuracy.png"))
plt.close()

# Gameplay Pattern Distribution
plt.figure()
df['gameplay_pattern'].hist()
plt.title("Gameplay Pattern Distribution")
plt.xlabel("Gameplay Pattern")
plt.ylabel("Frequency")
plt.savefig(os.path.join(BASE_DIR, "gameplay_pattern.png"))
plt.close()

print("\n✅ Preprocessing and Visualization Completed Successfully!")