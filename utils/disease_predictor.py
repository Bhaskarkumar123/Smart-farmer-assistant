import tensorflow as tf
import numpy as np
from PIL import Image

from utils.disease_solution import DISEASE_SOLUTIONS

# Load Model
model = tf.keras.models.load_model("models/plant_disease_model.h5")

CLASS_NAMES = [
    "Healthy",
    "Tomato Early Blight",
    "Tomato Late Blight",
    "Tomato Leaf Mold",
    "Tomato Mosaic Virus"
]

def predict_disease(image_path):

    img = Image.open(image_path).convert("RGB")

    img = img.resize((224,224))

    img = np.array(img) / 255.0

    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img, verbose=0)

    index = np.argmax(prediction)

    disease = CLASS_NAMES[index]

    confidence = float(np.max(prediction) * 100)

    solution = DISEASE_SOLUTIONS.get(
        disease,
        {
            "treatment": "Consult nearest agriculture expert.",
            "prevention": "Monitor the crop regularly."
        }
    )

    return f"""
Disease : {disease}

Confidence : {confidence:.2f} %

Treatment :
{solution['treatment']}

Prevention :
{solution['prevention']}
"""