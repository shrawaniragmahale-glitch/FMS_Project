import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
import joblib

# Load dataset
df = pd.read_csv("crop_yield.csv")

# Remove missing values
df = df.dropna()

# Features (numerical first)
X_numeric = df[[
    "Area",
    "Annual_Rainfall",
    "Fertilizer",
    "Pesticide",
    "Production"
]]

# Encode categorical variables
X_categorical = pd.get_dummies(df[["Crop", "Season", "State"]])

# Combine features
X = pd.concat([X_numeric, X_categorical], axis=1)

# Target
y = df["Yield"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestRegressor(n_estimators=200, random_state=42)

model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
r2 = r2_score(y_test, predictions)

print("Real Yield Model R2 Score:", r2)

# Save model
joblib.dump(model, "real_yield_model.pkl")

print("Real yield model saved successfully!")
