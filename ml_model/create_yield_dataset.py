import pandas as pd
import random

# Load real dataset
df = pd.read_csv("crop_dataset.csv")

# Function to generate realistic yield based on crop
def generate_yield(crop):
    if crop == "rice":
        return round(random.uniform(4, 6), 2)
    elif crop == "wheat":
        return round(random.uniform(3, 5), 2)
    elif crop == "maize":
        return round(random.uniform(5, 8), 2)
    elif crop == "cotton":
        return round(random.uniform(2, 4), 2)
    elif crop == "sugarcane":
        return round(random.uniform(8, 12), 2)
    else:
        return round(random.uniform(3, 7), 2)

# Create yield column
df["yield"] = df["label"].apply(generate_yield)

# Save new dataset
df.to_csv("crop_yield_dataset.csv", index=False)

print("Yield dataset created successfully!")
