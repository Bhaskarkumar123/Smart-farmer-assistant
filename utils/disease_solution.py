DISEASE_SOLUTIONS = {

    "Healthy":{

        "treatment":"No treatment required.",

        "prevention":"Continue regular monitoring."

    },

    "Tomato Early Blight":{

        "treatment":"Spray Mancozeb fungicide.",

        "prevention":"Remove infected leaves and avoid overwatering."

    },

    "Tomato Late Blight":{

        "treatment":"Apply Copper fungicide.",

        "prevention":"Maintain field hygiene."

    },

    "Tomato Leaf Mold":{

        "treatment":"Use Chlorothalonil spray.",

        "prevention":"Improve air circulation."

    },

    "Tomato Mosaic Virus":{

        "treatment":"Remove infected plants immediately.",

        "prevention":"Use virus-free seeds and disinfect tools."

    },

     "Potato Early Blight": {
        "treatment": "Spray Mancozeb or Chlorothalonil fungicide.",
        "prevention": "Practice crop rotation and remove infected debris."
    },
    "Potato Late Blight": {
        "treatment": "Apply Metalaxyl-based fungicide immediately.",
        "prevention": "Use resistant varieties and avoid excess moisture."
    },
    "Potato Black Scurf": {
        "treatment": "Treat seed tubers with fungicide before planting.",
        "prevention": "Use certified disease-free seed tubers."
    },
    "Corn Common Rust": {
        "treatment": "Apply fungicide containing Azoxystrobin.",
        "prevention": "Plant resistant hybrid varieties."
    },
    "Corn Gray Leaf Spot": {
        "treatment": "Spray Strobilurin-based fungicide.",
        "prevention": "Rotate crops and till field debris after harvest."
    },
    "Grape Black Rot": {
        "treatment": "Apply fungicide containing Myclobutanil.",
        "prevention": "Prune infected vines and improve air circulation."
    },
    "Apple Scab": {
        "treatment": "Spray Captan or Mancozeb fungicide.",
        "prevention": "Rake and destroy fallen leaves in autumn."
    },
    "Pepper Bacterial Spot": {
        "treatment": "Apply Copper-based bactericide.",
        "prevention": "Use disease-free seeds and avoid overhead watering."
    },

    "Rice Brown Spot": {
        "treatment": "Spray Mancozeb or Propiconazole fungicide.",
        "prevention": "Use balanced fertilization and avoid water stress."
    },

    "Rice Blast": {
        "treatment": "Apply Tricyclazole fungicide.",
        "prevention": "Use resistant varieties and avoid excess nitrogen."
    },
    "Wheat Rust": {
        "treatment": "Spray Propiconazole or Tebuconazole fungicide.",
        "prevention": "Plant rust-resistant wheat varieties."
    },
    "Wheat Powdery Mildew": {
        "treatment": "Apply Sulfur-based fungicide.",
        "prevention": "Avoid dense planting and ensure good air flow."
    },
    "Cotton Leaf Curl Virus": {
        "treatment": "No direct cure; remove infected plants.",
        "prevention": "Control whitefly vectors with insecticides."
    },
    "Cucumber Powdery Mildew": {
        "treatment": "Spray Sulfur or Potassium bicarbonate fungicide.",
        "prevention": "Ensure proper spacing and avoid overhead watering."
    },
    "Strawberry Leaf Scorch": {
        "treatment": "Apply Captan-based fungicide.",
        "prevention": "Remove infected leaves and improve air circulation."
    },
    "Peach Bacterial Spot": {
        "treatment": "Spray Copper-based bactericide.",
        "prevention": "Plant resistant varieties and avoid overhead irrigation."
    },
    "Cherry Powdery Mildew": {
        "treatment": "Apply Myclobutanil fungicide.",
        "prevention": "Prune trees for better air circulation."
    },
    "Soybean Rust": {
        "treatment": "Spray Triazole or Strobilurin fungicide.",
        "prevention": "Monitor fields regularly and plant early-maturing varieties."
    }



}

"""
terminal me installkarna h

pip install SpeechRecognition
pip install pydub
pip install ffmpeg-python

app.py me upper dalna h

import speech_recognition as sr
from werkzeug.utils import secure_filename
import os

# root ha voice ka app.py me rahe ga

@app.route("/voice_chat", methods=["POST"])
def voice_chat():

    try:

        audio = request.files.get("audio")

        if not audio:

            return jsonify({

                "status":"error",

                "reply":"No audio uploaded."

            })

        folder="static/voice"

        os.makedirs(folder,exist_ok=True)

        filename=secure_filename(audio.filename)

        filepath=os.path.join(folder,filename)

        audio.save(filepath)

        recognizer=sr.Recognizer()

        with sr.AudioFile(filepath) as source:

            data=recognizer.record(source)

            text=recognizer.recognize_google(data)

        # Existing chatbot

        intent=intent_engine.detect_intent(text)

        language=language_engine.detect_language(text)

        knowledge=knowledge_engine.search(intent,text)

        reply=response_engine.generate(

            intent,

            knowledge,

            language

        )

        return jsonify({

            "status":"success",

            "text":text,

            "reply":reply

        })

    except Exception as e:

        return jsonify({

            "status":"error",

            "reply":str(e)

        })



#  js me change karna parega

voiceBtn.addEventListener("click",function(){

    alert("Voice Chat Coming Soon");

});       
"""