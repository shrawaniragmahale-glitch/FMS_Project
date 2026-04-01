from flask import Flask, request, jsonify
import joblib
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

price_model = joblib.load("price_prediction_model.pkl")
state_encoder = joblib.load("state_encoder.pkl")
commodity_encoder = joblib.load("commodity_encoder.pkl")

# Load models
crop_model = joblib.load("crop_advisory_model.pkl")
yield_model = joblib.load("real_yield_model.pkl")
soil_model = joblib.load("soil_health_model.pkl")


@app.route("/predict_crop", methods=["POST"])
def predict_crop():
    data = request.json
    input_data = pd.DataFrame([data])
    prediction = crop_model.predict(input_data)

    return jsonify({
        "recommended_crop": prediction[0]
    })


@app.route("/predict_yield", methods=["POST"])
def predict_yield():
    data = request.json
    input_data = pd.DataFrame([data])
    prediction = yield_model.predict(input_data)

    return jsonify({
        "predicted_yield": float(prediction[0])
    })


@app.route("/predict_soil", methods=["POST"])
def predict_soil():
    data = request.json
    input_data = pd.DataFrame([data])

    prediction = soil_model.predict(input_data)

    N = data["N"]
    P = data["P"]
    K = data["K"]
    ph = data["ph"]
    moisture = data["moisture"]

    def score_parameter(value, ideal_min, ideal_max):
        if ideal_min <= value <= ideal_max:
            return 100
        else:
            distance = min(abs(value - ideal_min), abs(value - ideal_max))
            return max(0, 100 - distance * 2)

    score = (
        0.25 * score_parameter(N, 40, 100) +
        0.20 * score_parameter(P, 40, 100) +
        0.20 * score_parameter(K, 40, 100) +
        0.20 * score_parameter(ph, 6.0, 7.5) +
        0.15 * score_parameter(moisture, 30, 60)
    )

    fertilizer_recommendation = []
    application_method = []
    soil_improvement_advice = []
    ph_correction_advice = []
    moisture_management_advice = []

    if N < 40:
        fertilizer_recommendation.append("Apply Urea (Nitrogen fertilizer)")
        application_method.append("Apply in 2 split doses during crop growth stage")
    elif N > 120:
        soil_improvement_advice.append("Reduce nitrogen application to prevent crop damage")

    if P < 40:
        fertilizer_recommendation.append("Apply DAP or SSP (Phosphorus fertilizer)")
        application_method.append("Apply at time of sowing near root zone")

    if K < 40:
        fertilizer_recommendation.append("Apply MOP (Muriate of Potash)")
        application_method.append("Apply before flowering stage")

    if ph < 6.0:
        ph_correction_advice.append("Apply Agricultural Lime to increase soil pH")
        soil_improvement_advice.append("Incorporate organic compost to improve soil buffering")
    elif ph > 7.5:
        ph_correction_advice.append("Apply Gypsum to reduce alkalinity")
        soil_improvement_advice.append("Add organic matter to improve soil structure")

    if moisture < 30:
        moisture_management_advice.append("Adopt drip irrigation system")
        moisture_management_advice.append("Increase irrigation frequency")
    elif moisture > 70:
        moisture_management_advice.append("Improve drainage system")
        moisture_management_advice.append("Avoid waterlogging conditions")

    if score >= 85:
        soil_improvement_advice.append("Soil condition is optimal. Maintain current nutrient practices.")
    elif score >= 60:
        soil_improvement_advice.append("Soil condition is moderate. Balanced fertilization recommended.")
    else:
        soil_improvement_advice.append("Soil condition is poor. Immediate nutrient correction required.")

    return jsonify({
        "soil_health": prediction[0],
        "soil_score": round(score, 2),
        "fertilizer_recommendation": fertilizer_recommendation,
        "application_method": application_method,
        "soil_improvement_advice": soil_improvement_advice,
        "ph_correction_advice": ph_correction_advice,
        "moisture_management_advice": moisture_management_advice
    })


@app.route("/predict_price", methods=["POST"])
def predict_price():
    try:
        data = request.json

        state = data["STATE"]
        commodity = data["Commodity"]
        year = data["Year"]
        month = data["Month"]

        print("Received data:", data)

        if state not in state_encoder.classes_:
            return jsonify({
                "error": f"Unknown state: {state}"
            }), 400

        if commodity not in commodity_encoder.classes_:
            return jsonify({
                "error": f"Unknown commodity: {commodity}"
            }), 400

        state_encoded = state_encoder.transform([state])[0]
        commodity_encoded = commodity_encoder.transform([commodity])[0]

        input_df = pd.DataFrame([{
            "STATE": state_encoded,
            "Commodity": commodity_encoded,
            "Year": year,
            "Month": month
        }])

        prediction = price_model.predict(input_df)

        return jsonify({
            "predicted_price": round(float(prediction[0]), 2)
        })

    except Exception as e:
        print("Price API Error:", str(e))
        return jsonify({
            "error": str(e)
        }), 500
    
@app.route("/get_options", methods=["GET"])
def get_options():
    return jsonify({
        "states": list(state_encoder.classes_),
        "commodities": list(commodity_encoder.classes_),
        "markets": [
            "Pune APMC",
            "Nashik APMC",
            "Mumbai Market",
            "Nagpur Market",
            "Solapur Market"
        ]
    })

if __name__ == "__main__":
    app.run(debug=True)