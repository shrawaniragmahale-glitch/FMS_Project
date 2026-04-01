/* ======================================================
   dummydata.js
   Fake backend / dummy logic for FMS project
   NO DOM, NO UI CODE
====================================================== */

/* =======================
   DASHBOARD DATA
======================= */

const dashboardData = {
    totalCrops: 12,
    totalSoilsTested: 48,
    inventoryItems: 20,
    predictedProfit: "₹1,25,000"
};

/* =======================
   SOIL ANALYSIS
======================= */

function analyzeSoil(ph, nitrogen, phosphorus, potassium, moisture) {

    if (
        ph >= 6 && ph <= 7.5 &&
        nitrogen >= 40 &&
        phosphorus >= 30 &&
        potassium >= 30 &&
        moisture >= 20
    ) {
        return {
            cluster: "Cluster A",
            health: "Healthy",
            advisory: "Soil is fertile and suitable for most crops"
        };
    }

    if (ph >= 5 && ph < 6) {
        return {
            cluster: "Cluster B",
            health: "Moderate",
            advisory: "Add organic manure and nitrogen-based fertilizers"
        };
    }

    return {
        cluster: "Cluster C",
        health: "Poor",
        advisory: "Soil treatment required before cultivation"
    };
}

/* =======================
   CROP RECOMMENDATION
======================= */

function recommendCrop(soilType, season) {

    if (soilType === "Black" && season === "Kharif") {
        return ["Cotton", "Soybean"];
    }

    if (soilType === "Alluvial" && season === "Rabi") {
        return ["Wheat", "Mustard"];
    }

    return ["Rice", "Maize"];
}

/* =======================
   INVENTORY MANAGEMENT
======================= */

const inventoryData = [
    { name: "Urea Fertilizer", quantity: 50, status: "Available" },
    { name: "DAP Fertilizer", quantity: 10, status: "Low Stock" },
    { name: "Seeds", quantity: 0, status: "Out of Stock" }
];

function getInventoryStatus() {
    return inventoryData;
}

/* =======================
   PRICE PREDICTION
======================= */

function predictPrice(crop, season) {

    if (crop === "Wheat" && season === "Rabi") {
        return "₹2,200 per quintal";
    }

    if (crop === "Rice" && season === "Kharif") {
        return "₹2,000 per quintal";
    }

    return "₹1,800 per quintal";
}

/* =======================
   REPORT DATA
======================= */

function generateReport() {
    return {
        soilTests: 48,
        cropsGrown: 12,
        profit: "₹1,25,000",
        year: 2026
    };
}
/* =======================
   CROP YIELD + ADVISORY
======================= */

function analyzeCrop(cropName, area) {

    let yieldPerHectare = 0;
    let duration = "";
    let irrigation = "";
    let fertilizer = "";
    let generalAdvice = "";

    switch (cropName.toLowerCase()) {
        case "wheat":
            yieldPerHectare = 30;
            duration = "110–120 days";
            irrigation = "Irrigate every 10–12 days";
            fertilizer = "NPK at sowing, Urea after 30 days";
            generalAdvice = "Avoid waterlogging, monitor rust disease";
            break;

        case "rice":
            yieldPerHectare = 45;
            duration = "120–150 days";
            irrigation = "Maintain standing water during early stages";
            fertilizer = "DAP at transplanting, Urea in split doses";
            generalAdvice = "Control weeds in early growth stage";
            break;

        case "maize":
            yieldPerHectare = 25;
            duration = "90–100 days";
            irrigation = "Irrigate at tasseling and silking stage";
            fertilizer = "NPK + Zinc sulphate";
            generalAdvice = "Protect from stem borer";
            break;

        default:
            yieldPerHectare = 20;
            duration = "100–120 days";
            irrigation = "Irrigate as per soil moisture";
            fertilizer = "Apply balanced NPK fertilizer";
            generalAdvice = "Regular field monitoring required";
    }

    return {
        yieldPerHectare,
        totalYield: yieldPerHectare * area,
        duration,
        irrigation,
        fertilizer,
        generalAdvice
    };
}
