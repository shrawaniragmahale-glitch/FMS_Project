// ===============================
// CROP MANAGEMENT
// ===============================
const cropForm = document.getElementById("cropForm");

if (cropForm) {
    cropForm.addEventListener("submit", async function (e) {
        e.preventDefault();

        const data = {
            N: 50,
            P: 40,
            K: 45,
            temperature: parseFloat(document.getElementById("temperature").value),
            humidity: 60,
            ph: 6.5,
            rainfall: parseFloat(document.getElementById("rainfall").value)
        };

        try {
            const response = await fetch("http://127.0.0.1:5000/predict_yield", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            });

            if (!response.ok) {
                throw new Error("Failed to fetch crop prediction");
            }

            const result = await response.json();
            const area = parseFloat(document.getElementById("area").value);

            document.getElementById("predictedYield").innerText =
                result.predicted_yield + " tons/hectare";

            document.getElementById("totalProduction").innerText =
                (result.predicted_yield * area).toFixed(2) + " tons";

            document.getElementById("cropDuration").innerText = "90-120 days";
            document.getElementById("irrigationAdvice").innerText = "Moderate irrigation required";
            document.getElementById("fertilizerAdvice").innerText = "Use balanced NPK fertilizer";
            document.getElementById("generalAdvice").innerText = "Monitor crop growth regularly";

        } catch (error) {
            console.error("Crop module error:", error);
            alert("Error connecting to crop backend");
        }
    });
}

// ===============================
// SOIL MANAGEMENT
// ===============================
const soilForm = document.getElementById("soilForm");

if (soilForm) {
    soilForm.addEventListener("submit", async function (e) {
        e.preventDefault();

        const data = {
            N: parseInt(document.getElementById("nitrogen").value),
            P: parseInt(document.getElementById("phosphorus").value),
            K: parseInt(document.getElementById("potassium").value),
            ph: parseFloat(document.getElementById("soilPH").value),
            moisture: parseFloat(document.getElementById("moisture").value)
        };

        try {
            const response = await fetch("http://127.0.0.1:5000/predict_soil", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            });

            if (!response.ok) {
                throw new Error("Failed to fetch soil prediction");
            }

            const result = await response.json();

            document.getElementById("soilCluster").innerText = result.soil_health;
            document.getElementById("soilHealth").innerText = result.soil_score + " / 100";

            document.getElementById("fertilizerName").innerText =
                result.fertilizer_recommendation.length > 0
                    ? result.fertilizer_recommendation.join(", ")
                    : "No special fertilizer required";

            document.getElementById("fertilizerMethod").innerText =
                result.application_method.length > 0
                    ? result.application_method.join(", ")
                    : "Maintain balanced fertilizer application";

            document.getElementById("fertilizerTiming").innerText =
                result.moisture_management_advice.length > 0
                    ? result.moisture_management_advice.join(", ")
                    : "No special moisture timing needed";

            document.getElementById("fertilizerStop").innerText =
                result.ph_correction_advice.length > 0
                    ? result.ph_correction_advice.join(", ")
                    : "No pH caution required";

            document.getElementById("soilImprovement").innerText =
                result.soil_improvement_advice.length > 0
                    ? result.soil_improvement_advice.join(", ")
                    : "Soil condition is stable";

        } catch (error) {
            console.error("Soil module error:", error);
            alert("Error connecting to soil backend");
        }
    });
}

// ===============================
// INVENTORY MANAGEMENT
// ===============================
const inventoryForm = document.getElementById("inventoryForm");

if (inventoryForm) {
    inventoryForm.addEventListener("submit", function (e) {
        e.preventDefault();

        const stock = parseFloat(document.getElementById("currentStock").value);
        const usage = parseFloat(document.getElementById("avgUsage").value);

        const weeksLeft = stock / usage;

        document.getElementById("predictedRequirement").textContent =
            (usage * 4).toFixed(1) + " units/month";

        document.getElementById("shortageDate").textContent =
            weeksLeft.toFixed(1) + " weeks remaining";

        document.getElementById("reorderAdvice").textContent =
            weeksLeft < 2 ? "Reorder immediately" : "Stock sufficient";

        document.getElementById("requiredQuantity").textContent = "Based on crop stage";
        document.getElementById("applicationSchedule").textContent = "Weekly as per advisory";
        document.getElementById("usageMethod").textContent = "As per label instructions";
        document.getElementById("usageStop").textContent = "Stop if crop stress observed";
        document.getElementById("fieldPrepTools").textContent = "Plough, Harrow";
        document.getElementById("sowingTools").textContent = "Seed drill";
        document.getElementById("irrigationTools").textContent = "Drip lines, Sprinklers";
        document.getElementById("cropManagementTools").textContent = "Sprayers, Weeders";
        document.getElementById("harvestingTools").textContent = "Harvester, Sickles";
        document.getElementById("machineryNotes").textContent = "Use machinery based on field size";
    });
}
async function loadPriceOptions() {
    const stateSelect = document.getElementById("stateName");
    const cropSelect = document.getElementById("priceCropName");

    if (!stateSelect || !cropSelect) return;

    try {
        const response = await fetch("http://127.0.0.1:5000/get_options");

        if (!response.ok) {
            throw new Error("Failed to load options");
        }

        const data = await response.json();

        stateSelect.innerHTML = '<option value="">Select state</option>';
        cropSelect.innerHTML = '<option value="">Select crop</option>';

        data.states.forEach(state => {
            const option = document.createElement("option");
            option.value = state;
            option.textContent = state;
            stateSelect.appendChild(option);
        });

        data.commodities.forEach(crop => {
            const option = document.createElement("option");
            option.value = crop;
            option.textContent = crop;
            cropSelect.appendChild(option);
        });

    } catch (error) {
        console.error("Error loading price options:", error);
    }
}
// ===============================
// PRICE PREDICTION
// ===============================
const priceForm = document.getElementById("priceForm");

if (priceForm) {
    loadPriceOptions();

    priceForm.addEventListener("submit", async function (e) {
        e.preventDefault();

        const commodity = document.getElementById("priceCropName").value;
        const state = document.getElementById("stateName").value;
        const market = document.getElementById("marketName").value.trim();
        const year = parseInt(document.getElementById("priceYear").value);
        const month = parseInt(document.getElementById("priceMonth").value);

        const data = {
            STATE: state,
            Commodity: commodity,
            Year: year,
            Month: month
        };

        console.log("Sending price request:", data);

        try {
            const response = await fetch("http://127.0.0.1:5000/predict_price", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            });

            console.log("Response status:", response.status);

            const result = await response.json();
            console.log("Price result:", result);

            if (!response.ok) {
                throw new Error(result.error || "Failed to fetch price prediction");
            }

            const predictedPrice = Number(result.predicted_price);

            document.getElementById("predicted7DayPrice").innerText =
                "₹ " + predictedPrice.toFixed(2) + " per quintal";

            document.getElementById("shortTermTrend").innerText =
                predictedPrice > 2000 ? "Upward / Strong Market" : "Stable to Moderate";

            document.getElementById("sellingAdvice").innerText =
                predictedPrice > 2000
                    ? "Market looks favorable. Selling in short term may be beneficial."
                    : "Monitor the price for a few more days before selling.";

            document.getElementById("price30Days").innerText =
                "₹ " + (predictedPrice * 1.02).toFixed(2);

            document.getElementById("price60Days").innerText =
                "₹ " + (predictedPrice * 1.04).toFixed(2);

            document.getElementById("price90Days").innerText =
                "₹ " + (predictedPrice * 1.06).toFixed(2);

            document.getElementById("highPriceSeason").innerText =
                "Post-harvest low supply season";

            document.getElementById("lowPriceSeason").innerText =
                "Peak arrival / harvest season";

            document.getElementById("seasonalStability").innerText =
                predictedPrice > 2000 ? "Moderately volatile" : "Relatively stable";

            document.getElementById("cropDecision").innerText =
                predictedPrice > 2000
                    ? "This crop currently shows good market potential."
                    : "Compare with other crops before final decision.";

            document.getElementById("decisionExplanation").innerText =
                "Based on predicted market price for " + commodity +
                (market ? " in " + market : "") + ", " + state + ".";

        } catch (error) {
            console.error("Price module error:", error);
            alert(error.message || "Error connecting to price backend");
        }
    });
}