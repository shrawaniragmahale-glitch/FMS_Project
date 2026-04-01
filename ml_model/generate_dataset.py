import pandas as pd
import random

rows = []

crops = ["Rice", "Wheat", "Maize", "Cotton", "Sugarcane"]

for _ in range(3000):

    temperature = round(random.uniform(15, 40), 2)
    humidity = round(random.uniform(40, 90), 2)
    rainfall = round(random.uniform(20, 300), 2)

    N = random.randint(20, 120)
    P = random.randint(10, 80)
    K = random.randint(10, 80)

    ph = round(random.uniform(5.0, 8.0), 2)

    # --- RULE-BASED CROP LOGIC ---

    if rainfall > 200 and temperature > 25:
        crop = "Rice"
        yield_value = round(random.uniform(4, 6), 2)

    elif temperature < 25 and rainfall < 150:
        crop = "Wheat"
        yield_value = round(random.uniform(3, 5), 2)

    elif 100 < rainfall < 200 and 6.0 < ph < 7.5:
        crop = "Maize"
        yield_value = round(random.uniform(4, 7), 2)

    elif temperature > 30 and rainfall < 120:
        crop = "Cotton"
        yield_value = round(random.uniform(2, 4), 2)

    else:
        crop = "Sugarcane"
        yield_value = round(random.uniform(6, 10), 2)

    rows.append([
        N, P, K, temperature, humidity,
        ph, rainfall, crop, yield_value
    ])

df = pd.DataFrame(rows, columns=[
    "N", "P", "K", "temperature",
    "humidity", "ph", "rainfall",
    "crop", "yield"
])

df.to_csv("agriculture_dataset.csv", index=False)

print("Upgraded dataset generated successfully with 3000 rows!")
