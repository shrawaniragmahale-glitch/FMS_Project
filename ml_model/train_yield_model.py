import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
import joblib

# Load dataset
df = pd.read_csv("crop_yield_dataset.csv")

# Convert crop label to numbers
df = pd.get_dummies(df, columns=["label"])

# Features
X = df.drop("yield", axis=1)

# Target
y = df["yield"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestRegressor(n_estimators=200, random_state=42)

model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
r2 = r2_score(y_test, predictions)

print("Yield Model R2 Score:", r2)

# Save model
joblib.dump(model, "yield_prediction_model.pkl")

print("Yield model saved successfully!")
