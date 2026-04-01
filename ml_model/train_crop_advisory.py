import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load real dataset
df = pd.read_csv("crop_dataset.csv")

# Features
X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]

# Target
y = df["label"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestClassifier(n_estimators=200, random_state=42)

model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Real Dataset Model Accuracy:", accuracy)

# Save
joblib.dump(model, "crop_advisory_model.pkl")

print("Crop advisory model saved successfully!")
