import matplotlib
matplotlib.use('Agg')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler

# 🔹 Step 1: Load Dataset
df = pd.read_csv("cheating_detection_dataset.csv")

print("Original Dataset:\n", df.head())

# 🔹 Step 2: Data Cleaning
df = df.dropna()
df = df.drop_duplicates()

# 🔹 Step 3: Feature Engineering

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

# 🔹 Step 4: Normalization (0–1 scaling)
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

# 🔹 Step 5: Rounding (<= 5 decimal places)
df[columns_to_scale] = df[columns_to_scale].round(5)

# 🔹 Step 6: Save Processed Dataset
df.to_csv("processed_dataset.csv", index=False)

print("\nProcessed Dataset:\n", df.head())

# 🔹 Step 7: Data Visualization (Saved as images)

# 📊 1. Accuracy Distribution
plt.figure()
df['Accuracy'].hist()
plt.title("Accuracy Distribution")
plt.xlabel("Accuracy")
plt.ylabel("Frequency")
plt.savefig("accuracy.png")
plt.close()

# 📊 2. KDR vs Accuracy
plt.figure()
plt.scatter(df['KDR'], df['Accuracy'])
plt.title("KDR vs Accuracy")
plt.xlabel("KDR")
plt.ylabel("Accuracy")
plt.savefig("kdr_vs_accuracy.png")
plt.close()

# 📊 3. Gameplay Pattern Distribution
plt.figure()
df['gameplay_pattern'].hist()
plt.title("Gameplay Pattern Distribution")
plt.xlabel("Gameplay Pattern")
plt.ylabel("Frequency")
plt.savefig("gameplay_pattern.png")
plt.close()

print("\n✅ Preprocessing and Visualization Completed Successfully!")