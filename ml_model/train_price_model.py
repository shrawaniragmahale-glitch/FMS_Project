import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

# Load dataset
df = pd.read_csv("Agriculture_price_dataset.csv")

# Convert date
df["Price Date"] = pd.to_datetime(df["Price Date"])

# Extract features
df["Year"] = df["Price Date"].dt.year
df["Month"] = df["Price Date"].dt.month

# Keep required columns
df = df[["STATE", "Commodity", "Year", "Month", "Modal_Price"]]

# Remove missing values
df = df.dropna()

# Encode categorical columns
state_encoder = LabelEncoder()
commodity_encoder = LabelEncoder()

df["STATE"] = state_encoder.fit_transform(df["STATE"])
df["Commodity"] = commodity_encoder.fit_transform(df["Commodity"])

# Features and target
X = df[["STATE", "Commodity", "Year", "Month"]]
y = df["Modal_Price"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    n_jobs=-1,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
r2 = r2_score(y_test, predictions)

print("Price Model R2 Score:", r2)

# Save model and encoders
joblib.dump(model, "price_prediction_model.pkl")
joblib.dump(state_encoder, "state_encoder.pkl")
joblib.dump(commodity_encoder, "commodity_encoder.pkl")

print("Price model saved successfully!")