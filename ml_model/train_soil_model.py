import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

df = pd.read_csv("soil_health_dataset.csv")

X = df[["N", "P", "K", "ph", "moisture"]]
y = df["soil_health"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Advanced Soil Model Accuracy:", accuracy)

joblib.dump(model, "soil_health_model.pkl")

print("Advanced soil model saved successfully!")
