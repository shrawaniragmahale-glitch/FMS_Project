import pandas as pd
import random

def score_parameter(value, ideal_min, ideal_max):

    if ideal_min <= value <= ideal_max:
        return 100
    else:
        # penalty for deviation
        distance = min(abs(value - ideal_min), abs(value - ideal_max))
        score = max(0, 100 - distance * 2)
        return score


data = []

for _ in range(3000):

    N = random.randint(10, 140)
    P = random.randint(10, 140)
    K = random.randint(10, 140)
    ph = round(random.uniform(4.5, 8.5), 1)
    moisture = random.randint(10, 80)

    # Compute weighted score
    score_N = score_parameter(N, 40, 100)
    score_P = score_parameter(P, 40, 100)
    score_K = score_parameter(K, 40, 100)
    score_ph = score_parameter(ph, 6.0, 7.5)
    score_moisture = score_parameter(moisture, 30, 60)

    # Weighted total score
    total_score = (
        0.25 * score_N +
        0.20 * score_P +
        0.20 * score_K +
        0.20 * score_ph +
        0.15 * score_moisture
    )

    # Health category
    if total_score >= 80:
        health = "Good"
    elif total_score >= 50:
        health = "Moderate"
    else:
        health = "Poor"

    data.append([N, P, K, ph, moisture, total_score, health])


df = pd.DataFrame(data, columns=[
    "N", "P", "K", "ph", "moisture", "soil_score", "soil_health"
])

df.to_csv("soil_health_dataset.csv", index=False)

print("Advanced soil dataset created successfully!")
