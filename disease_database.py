# Part 1 to 38 Disease

disease_database = {

    "Apple___Apple_scab": {
        "symptoms": [
            "Olive-green spots on leaves",
            "Dark scabby lesions on fruits",
            "Premature leaf fall"
        ],
        "treatment": "Spray Mancozeb or Captan fungicide every 7–10 days.",
        "prevention": "Remove infected leaves, prune trees, improve air circulation.",
        "severity": "Medium",
        "fungicide": "Captan, Mancozeb",
        "organic": "Neem Oil Spray + Compost Tea"
    },

    "Apple___Black_rot": {
        "symptoms": [
            "Brown circular leaf spots",
            "Black rotten fruits",
            "Dark lesions on branches"
        ],
        "treatment": "Apply Copper-based fungicide immediately.",
        "prevention": "Destroy infected fruits and prune diseased branches.",
        "severity": "High",
        "fungicide": "Copper Oxychloride",
        "organic": "Neem Oil + Baking Soda Spray"
    },

    "Apple___Cedar_apple_rust": {
        "symptoms": [
            "Yellow-orange spots on leaves",
            "Orange fungal lesions",
            "Leaf drop"
        ],
        "treatment": "Spray Myclobutanil fungicide.",
        "prevention": "Remove nearby cedar trees and infected leaves.",
        "severity": "Medium",
        "fungicide": "Myclobutanil",
        "organic": "Sulfur Spray"
    },

    "Apple___healthy": {
        "symptoms": [
            "Healthy green leaves",
            "No visible spots",
            "Normal fruit growth"
        ],
        "treatment": "No treatment required.",
        "prevention": "Continue proper irrigation and balanced fertilization.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Regular Compost Application"
    },

    "Blueberry___healthy": {
        "symptoms": [
            "Healthy green foliage",
            "Normal berry production",
            "No disease symptoms"
        ],
        "treatment": "No treatment required.",
        "prevention": "Maintain soil moisture and balanced nutrition.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Organic Compost"
    },

    "Cherry_(including_sour)___Powdery_mildew": {
        "symptoms": [
            "White powdery patches",
            "Leaf curling",
            "Reduced fruit quality"
        ],
        "treatment": "Spray Sulfur or Potassium Bicarbonate fungicide.",
        "prevention": "Increase air circulation and avoid excessive humidity.",
        "severity": "Medium",
        "fungicide": "Sulfur, Potassium Bicarbonate",
        "organic": "Neem Oil Spray"
    },

    "Cherry_(including_sour)___healthy": {
        "symptoms": [
            "Healthy leaves",
            "Good fruit formation",
            "No fungal spots"
        ],
        "treatment": "No treatment required.",
        "prevention": "Regular watering and pruning.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Organic Compost"
    },

    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "symptoms": [
            "Long gray rectangular lesions",
            "Yellowing leaves",
            "Reduced photosynthesis"
        ],
        "treatment": "Apply Azoxystrobin or Pyraclostrobin fungicide.",
        "prevention": "Practice crop rotation and remove crop debris.",
        "severity": "High",
        "fungicide": "Azoxystrobin",
        "organic": "Neem Extract Spray"
    },

    "Corn_(maize)___Common_rust_": {
        "symptoms": [
            "Small reddish-brown pustules",
            "Rust-colored spores",
            "Leaf drying"
        ],
        "treatment": "Apply Propiconazole fungicide.",
        "prevention": "Grow resistant hybrids and monitor crops regularly.",
        "severity": "Medium",
        "fungicide": "Propiconazole",
        "organic": "Garlic + Neem Spray"
    },

    "Corn_(maize)___Northern_Leaf_Blight": {
        "symptoms": [
            "Long cigar-shaped gray lesions",
            "Leaf blight",
            "Reduced grain yield"
        ],
        "treatment": "Spray Mancozeb or Azoxystrobin.",
        "prevention": "Crop rotation and resistant varieties.",
        "severity": "High",
        "fungicide": "Mancozeb, Azoxystrobin",
        "organic": "Compost Tea + Neem Oil"
    },

        "Corn_(maize)___healthy": {
        "symptoms": [
            "Healthy green leaves",
            "Strong stem",
            "Normal grain development"
        ],
        "treatment": "No treatment required.",
        "prevention": "Maintain balanced fertilization and proper irrigation.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Organic Compost"
    },

    "Grape___Black_rot": {
        "symptoms": [
            "Brown circular leaf spots",
            "Black shriveled grapes",
            "Dark lesions on stems"
        ],
        "treatment": "Apply Mancozeb or Captan fungicide.",
        "prevention": "Remove infected fruits and prune affected vines.",
        "severity": "High",
        "fungicide": "Captan, Mancozeb",
        "organic": "Neem Oil Spray"
    },

    "Grape___Esca_(Black_Measles)": {
        "symptoms": [
            "Tiger stripe leaves",
            "Dark spots on berries",
            "Sudden vine decline"
        ],
        "treatment": "Remove infected branches and apply protective fungicide.",
        "prevention": "Avoid pruning wounds and sanitize tools.",
        "severity": "High",
        "fungicide": "Thiophanate-methyl",
        "organic": "Copper-based Organic Spray"
    },

    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "symptoms": [
            "Brown irregular leaf spots",
            "Dry leaf edges",
            "Premature leaf fall"
        ],
        "treatment": "Spray Copper Oxychloride.",
        "prevention": "Maintain vineyard sanitation and remove infected leaves.",
        "severity": "Medium",
        "fungicide": "Copper Oxychloride",
        "organic": "Neem Oil Spray"
    },

    "Grape___healthy": {
        "symptoms": [
            "Healthy green leaves",
            "Healthy grape clusters",
            "No disease symptoms"
        ],
        "treatment": "No treatment required.",
        "prevention": "Regular irrigation and balanced fertilizer.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Vermicompost"
    },

    "Orange___Haunglongbing_(Citrus_greening)": {
        "symptoms": [
            "Yellow shoots",
            "Misshapen fruits",
            "Leaf mottling"
        ],
        "treatment": "Control psyllid insects and remove infected trees.",
        "prevention": "Use disease-free seedlings and monitor orchard regularly.",
        "severity": "Very High",
        "fungicide": "No effective fungicide available",
        "organic": "Neem Oil for Psyllid Control"
    },

    "Peach___Bacterial_spot": {
        "symptoms": [
            "Small black spots",
            "Leaf holes",
            "Fruit lesions"
        ],
        "treatment": "Apply Copper-based bactericide.",
        "prevention": "Avoid overhead irrigation and prune infected branches.",
        "severity": "High",
        "fungicide": "Copper Hydroxide",
        "organic": "Copper Soap Spray"
    },

    "Peach___healthy": {
        "symptoms": [
            "Healthy green leaves",
            "Normal fruit growth",
            "No visible disease"
        ],
        "treatment": "No treatment required.",
        "prevention": "Maintain regular irrigation and orchard hygiene.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Farmyard Manure"
    },

    "Pepper,_bell___Bacterial_spot": {
        "symptoms": [
            "Water-soaked leaf spots",
            "Yellow halos",
            "Fruit lesions"
        ],
        "treatment": "Spray Copper bactericide.",
        "prevention": "Use certified seeds and avoid overhead watering.",
        "severity": "High",
        "fungicide": "Copper Oxychloride",
        "organic": "Neem Oil Spray"
    },

    "Pepper,_bell___healthy": {
        "symptoms": [
            "Healthy leaves",
            "Healthy fruits",
            "Normal plant growth"
        ],
        "treatment": "No treatment required.",
        "prevention": "Maintain balanced nutrition and proper watering.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Organic Compost"
    },    "Potato___Early_blight": {
        "symptoms": [
            "Brown concentric spots on leaves",
            "Yellowing around lesions",
            "Leaf drying"
        ],
        "treatment": "Spray Mancozeb or Chlorothalonil every 7–10 days.",
        "prevention": "Use certified seeds and practice crop rotation.",
        "severity": "High",
        "fungicide": "Mancozeb, Chlorothalonil",
        "organic": "Neem Oil Spray + Compost Tea"
    },

    "Potato___Late_blight": {
        "symptoms": [
            "Water-soaked dark lesions",
            "White fungal growth",
            "Rapid leaf collapse"
        ],
        "treatment": "Apply Metalaxyl or Copper fungicide immediately.",
        "prevention": "Avoid excessive moisture and remove infected plants.",
        "severity": "Very High",
        "fungicide": "Metalaxyl, Copper Oxychloride",
        "organic": "Copper Soap Spray"
    },

    "Potato___healthy": {
        "symptoms": [
            "Healthy green foliage",
            "No leaf spots",
            "Normal tuber growth"
        ],
        "treatment": "No treatment required.",
        "prevention": "Maintain balanced fertilizer and irrigation.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Organic Compost"
    },

    "Raspberry___healthy": {
        "symptoms": [
            "Healthy green leaves",
            "Normal cane growth",
            "Healthy fruits"
        ],
        "treatment": "No treatment required.",
        "prevention": "Regular pruning and watering.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Vermicompost"
    },

    "Soybean___healthy": {
        "symptoms": [
            "Healthy leaves",
            "Normal pod formation",
            "Strong plant growth"
        ],
        "treatment": "No treatment required.",
        "prevention": "Maintain soil fertility and irrigation.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Organic Manure"
    },

    "Squash___Powdery_mildew": {
        "symptoms": [
            "White powder on leaves",
            "Leaf yellowing",
            "Reduced plant growth"
        ],
        "treatment": "Apply Sulfur or Potassium Bicarbonate spray.",
        "prevention": "Improve air circulation and avoid overcrowding.",
        "severity": "Medium",
        "fungicide": "Wettable Sulfur",
        "organic": "Neem Oil + Baking Soda Spray"
    },

    "Strawberry___Leaf_scorch": {
        "symptoms": [
            "Purple leaf spots",
            "Dry leaf margins",
            "Leaf scorch"
        ],
        "treatment": "Spray Captan fungicide.",
        "prevention": "Remove infected leaves and avoid excess moisture.",
        "severity": "Medium",
        "fungicide": "Captan",
        "organic": "Neem Oil Spray"
    },

    "Strawberry___healthy": {
        "symptoms": [
            "Healthy green leaves",
            "Healthy fruits",
            "No disease symptoms"
        ],
        "treatment": "No treatment required.",
        "prevention": "Proper watering and mulching.",
        "severity": "Healthy",
        "fungicide": "Not Required",
        "organic": "Organic Compost"
    },

    "Tomato___Bacterial_spot": {
        "symptoms": [
            "Small dark spots",
            "Yellow leaf edges",
            "Fruit lesions"
        ],
        "treatment": "Spray Copper bactericide.",
        "prevention": "Use disease-free seeds and avoid overhead watering.",
        "severity": "High",
        "fungicide": "Copper Hydroxide",
        "organic": "Neem Oil Spray"
    },

    "Tomato___Early_blight": {
        "symptoms": [
            "Brown concentric rings",
            "Yellow leaves",
            "Leaf drop"
        ],
        "treatment": "Apply Mancozeb or Chlorothalonil.",
        "prevention": "Crop rotation and remove infected leaves.",
        "severity": "High",
        "fungicide": "Mancozeb",
        "organic": "Compost Tea + Neem Oil"
    },"Tomato___Late_blight": {
    "symptoms": [
        "Large dark brown spots",
        "White mold under leaves",
        "Fruit rot"
    ],
    "treatment": "Apply Metalaxyl or Mancozeb immediately.",
    "prevention": "Avoid wet foliage and improve drainage.",
    "severity": "Very High",
    "fungicide": "Metalaxyl + Mancozeb",
    "organic": "Copper Spray + Neem Oil"
},

"Tomato___Leaf_Mold": {
    "symptoms": [
        "Yellow patches on upper leaf",
        "Olive green mold below leaf",
        "Leaf drying"
    ],
    "treatment": "Spray Chlorothalonil fungicide.",
    "prevention": "Reduce humidity inside crop.",
    "severity": "Medium",
    "fungicide": "Chlorothalonil",
    "organic": "Neem Oil Spray"
},

"Tomato___Septoria_leaf_spot": {
    "symptoms": [
        "Small circular brown spots",
        "Yellow halo around spots",
        "Premature leaf drop"
    ],
    "treatment": "Apply Mancozeb or Copper fungicide.",
    "prevention": "Rotate crops and remove infected leaves.",
    "severity": "High",
    "fungicide": "Mancozeb",
    "organic": "Copper Spray"
},

"Tomato___Spider_mites Two-spotted_spider_mite": {
    "symptoms": [
        "Tiny yellow dots",
        "Fine webbing",
        "Leaf drying"
    ],
    "treatment": "Spray Abamectin or Miticide.",
    "prevention": "Maintain humidity and inspect regularly.",
    "severity": "Medium",
    "fungicide": "Abamectin",
    "organic": "Neem Oil + Soap Spray"
},

"Tomato___Target_Spot": {
    "symptoms": [
        "Circular brown lesions",
        "Concentric rings",
        "Leaf yellowing"
    ],
    "treatment": "Apply Chlorothalonil fungicide.",
    "prevention": "Avoid overhead irrigation.",
    "severity": "High",
    "fungicide": "Chlorothalonil",
    "organic": "Copper Spray"
},

"Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
    "symptoms": [
        "Yellow curled leaves",
        "Stunted plant",
        "Poor fruit production"
    ],
    "treatment": "No direct cure. Remove infected plants.",
    "prevention": "Control whiteflies and use resistant varieties.",
    "severity": "Very High",
    "fungicide": "Not Applicable",
    "organic": "Neem Oil to control whiteflies"
},

"Tomato___Tomato_mosaic_virus": {
    "symptoms": [
        "Mosaic leaf pattern",
        "Leaf curling",
        "Reduced fruit size"
    ],
    "treatment": "Remove infected plants immediately.",
    "prevention": "Disinfect tools and use certified seeds.",
    "severity": "Very High",
    "fungicide": "Not Applicable",
    "organic": "Milk Spray + Sanitation"
},

"Tomato___healthy": {
    "symptoms": [
        "Healthy green leaves",
        "No visible disease",
        "Normal growth"
    ],
    "treatment": "No treatment required.",
    "prevention": "Continue proper irrigation and fertilization.",
    "severity": "Healthy",
    "fungicide": "None",
    "organic": "Regular Compost Application"
}

}

