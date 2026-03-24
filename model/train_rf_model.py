import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

from preprocessing.preprocess import preprocess_data

# Load dataset
df = pd.read_csv("data.csv")

# Apply preprocessing
df = preprocess_data(df)

# Features (X) and Target (y)
X = df.drop(['Player_ID', 'Label'], axis=1)
y = df['Label']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
rf_model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    random_state=42
)

# Train model
rf_model.fit(X_train, y_train)

# Predictions
y_pred = rf_model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Save model
with open("model/rf_model.pkl", "wb") as f:
    pickle.dump(rf_model, f)

print("\n✅ Random Forest model saved successfully!")