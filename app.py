from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_mysqldb import MySQL
import requests
from config import OPENWEATHER_API_KEY
from datetime import datetime
import os
import random
from werkzeug.utils import secure_filename
import tensorflow as tf
import numpy as np
import json
from PIL import Image
from disease_database import disease_database
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from flask import send_file
from flask import jsonify, request
from services.intent_engine import IntentEngine
from services.language_engine import LanguageEngine
from services.knowledge_engine import KnowledgeEngine
from services.response_engine import ResponseEngine
from io import BytesIO

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
from MySQLdb.cursors import DictCursor

from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_CENTER
import io


app = Flask(__name__)
app.secret_key = "smart_farmer_secret_key_2026"

# ==========================
# Smart Farmer AI Engines
# ==========================

intent_engine = IntentEngine()
language_engine = LanguageEngine()
knowledge_engine = KnowledgeEngine()
response_engine = ResponseEngine()


# ==========================
# MySQL Configuration
# ==========================
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "Bhaskar741"
app.config["MYSQL_DB"] = "smart_farmer"



mysql = MySQL(app)

# ===========================
# Chat History Save Function
# ===========================

def save_chat(user_id, message, reply):

    cur = mysql.connection.cursor()

    title = message[:40]

    cur.execute("""
        INSERT INTO chat_history
        (user_id, title, user_message, bot_reply)
        VALUES (%s, %s, %s, %s)
    """, (user_id, title, message, reply))

    mysql.connection.commit()

    cur.close()

# ===========================
# Disease Solution
# ===========================

DISEASE_INFO = {

    "Healthy": {
        "solution": "Plant is healthy. No treatment required."
    },

    "Tomato Early Blight": {
        "solution": "Spray Mancozeb 75 WP @2g/L water every 7 days. Remove infected leaves."
    },

    "Tomato Late Blight": {
        "solution": "Spray Copper Oxychloride. Avoid excess irrigation."
    },

    "Tomato Leaf Mold": {
        "solution": "Improve ventilation. Spray Chlorothalonil."
    },

    "Tomato Mosaic Virus": {
        "solution": "Remove infected plants. Control aphids."
    }

}

  


# ==============================
# Load AI Model
# ==============================

model = tf.keras.models.load_model("models/plant_disease_model.h5")

with open("models/class_names.json", "r") as f:
    class_names = json.load(f)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ==========================
# Routes
# ==========================

# ===========================
# Home
# ===========================
@app.route("/")
def home():
    return render_template("index.html")

# ===========================
# Login
# ===========================

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )
        user = cur.fetchone()
        cur.close()
        if user:
            session["logged_in"] = True
            session["user_id"] = user[0]
            session["fullname"] = user[1]
            session["email"] = user[2]

            return redirect(url_for("dashboard"))
        flash("Invalid Email or Password", "danger")
    return render_template("login.html")
   
# ===========================
# Register
# ===========================

@app.route("/register", methods=["GET", "POST"])
def register():
     if request.method == "POST":
         fullname = request.form["fullname"]
         email = request.form["email"]
         password = request.form["password"]

         cur = mysql.connection.cursor()

         cur.execute(
             "INSERT INTO users(fullname, email, password) VALUE (%s, %s, %s)",
             (fullname, email, password)
         )
         mysql.connection.commit()
         cur.close()

         return redirect(url_for("login"))
     return render_template("register.html")

# ===========================
# DashBoard
# ===========================
@app.route("/dashboard")
def dashboard():
    if "logged_in" not in session:
        return redirect(url_for("login"))
    return render_template(
        "dashboard.html",
        fullname=session["fullname"]
    )
         
    
# ===========================
# Weather
# ===========================

@app.route("/weather", methods=["GET", "POST"])
def weather():

    if "logged_in" not in session:
        return redirect(url_for("login"))

    city = "Delhi"

    forecast = []
    hourly_forecast = []
    chart_labels = []
    chart_temp = []
    aqi = {}
    uv = "--"

    if request.method == "POST":

        latitude = request.form.get("latitude")
        longitude = request.form.get("longitude")

        if latitude and longitude:

            url = f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={OPENWEATHER_API_KEY}&units=metric"

        else:

            city = request.form.get("city", "Delhi")
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"

    else:

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"

    # API Call (Ye sirf ek baar hoga)
    response = requests.get(url)

    weather = {}

    if response.status_code == 200:
        data = response.json()

        weather = {
            "city": data["name"],
            "country": data["sys"]["country"],

            "temp": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],

            "description": data["weather"][0]["description"].title(),
            "wind": data["wind"]["speed"],
            "visibility": data.get("visibility", 0) / 1000,
            "sunrise": datetime.fromtimestamp(
                data["sys"]["sunrise"]
            ).strftime("%I:%M %p"),

            "sunset": datetime.fromtimestamp(
                data["sys"]["sunset"]
            ).strftime("%I:%M %p"),

            "lat": data["coord"]["lat"],
            "lon": data["coord"]["lon"],
            "rain": data.get("rain", {}).get("1h", 0)
        }
        forecast = []

        forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={weather['city']}&appid={OPENWEATHER_API_KEY}&units=metric"

        forecast_response = requests.get(forecast_url)
        if forecast_response.status_code == 200:
           forecast_data = forecast_response.json()
           for item in forecast_data["list"][::8]:

            forecast.append({
                "date": item["dt_txt"].split()[0],
                "temp": item["main"]["temp"],
                "icon": item["weather"][0]["icon"]

        })
            # ==========================
            # Hourly Forecast
            # ==========================

    hourly_forecast = []

    if forecast_response.status_code == 200:
        hourly_data = forecast_response.json()

        # Next 8 entries = 24 Hours (3-hour interval)
        for item in hourly_data["list"][:8]:

            chart_labels.append(
                    datetime.strptime(
                        item["dt_txt"],
                        "%Y-%m-%d %H:%M:%S"
                    ).strftime("%I %p")
                )
            chart_temp.append(item["main"]["temp"])

            hourly_forecast.append({
                "time": datetime.strptime(
                    item["dt_txt"],
                    "%Y-%m-%d %H:%M:%S"
                ).strftime("%I:%M %p"),

                "temp": item["main"]["temp"],
                "icon": item["weather"][0]["icon"],
                "desc": item["weather"][0]["description"].title()
        })
            # ==========================
               # Air Quality
            # ==========================

    air_url = f"https://api.openweathermap.org/data/2.5/air_pollution?lat={weather['lat']}&lon={weather['lon']}&appid={OPENWEATHER_API_KEY}"

    air_response = requests.get(air_url)
    if air_response.status_code == 200:
        air_data = air_response.json()
        aqi_value = air_data["list"][0]["main"]["aqi"]
        status = {
            1: "Good 😊",
            2: "Fair 🙂",
            3: "Moderate 😐",
            4: "Poor 😷",
            5: "Very Poor ☠"
        }
        aqi = {
            "value": aqi_value,
            "status": status[aqi_value]
        }
    else:
        weather = {
            "city": city,
            "country": "--",
            "temp": "--",
            "feels_like": "--",
            "humidity": "--",
            "description": "City Not Found",
            "wind": "--",
            "visibility": "--",
            "sunrise": "--",
            "sunset": "--",
            "lat": "--",
            "lon": "--",
            "rain": "--"
        }
    return render_template(
    "weather.html",
    fullname=session["fullname"],
    weather=weather,
    forecast=forecast,
    hourly_forecast=hourly_forecast,
    aqi=aqi,
    uv=uv,
    chart_labels=chart_labels,
    chart_temp=chart_temp
)
disease_db = [
{
"name":"Healthy Leaf",
"confidence":99.2,
"treatment":"No treatment required.",
"prevention":"Continue proper irrigation and fertilizer."
},

{
"name":"Tomato Early Blight",
"confidence":97.8,
"treatment":"Spray Mancozeb fungicide every 7 days.",
"prevention":"Remove infected leaves and avoid overwatering."
},

{
"name":"Leaf Spot",
"confidence":96.5,
"treatment":"Apply Copper Oxychloride spray.",
"prevention":"Keep field clean and avoid water logging."
},

{
"name":"Powdery Mildew",
"confidence":95.7,
"treatment":"Use Sulfur Fungicide.",
"prevention":"Improve air circulation."
}
]

# ===========================
# Disease Detection
# ===========================

@app.route("/disease", methods=["GET", "POST"])
def disease():
    if "logged_in" not in session:
        return redirect(url_for("login"))

    prediction = None
    confidence = None
    treatment = None
    prevention = None
    image_file = None

    symptoms = []
    severity = "Unknown"
    fungicide = "Not Available"
    organic = "Not Available"

    if request.method == "POST":
        file = request.files.get("leaf_image")
        if file and file.filename != "":
            # Save Image
            filename = secure_filename(file.filename)

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )
            file.save(filepath)
            image_file = filepath

            # ===========================
            # Image Preprocessing
            # ===========================

            image = Image.open(filepath).convert("RGB")
            image = image.resize((224, 224))

            img = np.array(image)
            img = img / 255.0
            img = np.expand_dims(img, axis=0)

            # ===========================
            # AI Prediction
            # ===========================

            pred = model.predict(img, verbose=0)
            index = np.argmax(pred)
            prediction = class_names[index]
            confidence = round(float(pred[0][index]) * 100, 2)
            info = disease_database.get(prediction)
            if info:

                symptoms = info["symptoms"]
                treatment = info["treatment"]
                prevention = info["prevention"]
                severity = info["severity"]
                fungicide = info["fungicide"]
                organic = info["organic"]

            else:

                symptoms = []
                treatment = "Consult an agricultural expert."
                prevention = "Maintain proper crop management practices."
                severity = "Unknown"
                fungicide = "Not Available"
                organic = "Not Available"

          # ===========================
          # Save Prediction History
          # ===========================
            print("Prediction :", prediction)
            print("Confidence :", confidence)
            print("Image :", image_file)
            print("User ID :", session["user_id"])
            cursor = mysql.connection.cursor()

            try:
                cursor = mysql.connection.cursor()

                cursor.execute("""
                INSERT INTO disease_history
                (user_id, disease_name, confidence, image)
                VALUES (%s,%s,%s,%s)
                """,(
                    session["user_id"],
                    prediction,
                    confidence,
                    image_file
                    ))

                mysql.connection.commit()
                print("Saved Successfully")
            except Exception as e:
                    print("Database Error:", e)
            finally:
                    cursor.close()

    return render_template(
        "disease.html",
        fullname=session["fullname"],
        prediction=prediction,
        confidence=confidence,
        symptoms=symptoms,
        treatment=treatment,
        prevention=prevention,
        severity=severity,
        fungicide=fungicide,
        organic=organic,
        image_file=image_file
    )

# ===========================
# Download PDF
# ===========================
@app.route("/download_pdf/<int:history_id>")
def download_pdf(history_id):

    if "logged_in" not in session:
        return redirect(url_for("login"))

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT disease_name,
               confidence,
               report_date
        FROM disease_history
        WHERE id=%s
    """, (history_id,))

    report = cursor.fetchone()
    cursor.close()

    if report is None:
        return "Report Not Found"
    disease = report[0]
    confidence = report[1]
    report_date = report[2]

    pdf_folder = "static/reports"
    os.makedirs(pdf_folder, exist_ok=True)
    pdf_path = os.path.join(
        pdf_folder,
        f"report_{history_id}.pdf"
    )
    c = canvas.Canvas(pdf_path, pagesize=letter)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(170, 770, "Smart Farmer AI Report")
    c.setFont("Helvetica", 12)

    c.drawString(50, 720, f"Report ID : {history_id}")
    c.drawString(50, 690, f"Disease : {disease}")
    c.drawString(50, 660, f"Confidence : {confidence}%")
    c.drawString(50, 630, f"Date : {report_date}")

    c.line(50, 610, 550, 610)

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 580, "AI Recommendation")

    c.setFont("Helvetica", 12)
    c.drawString(
        50,
        550,
        "Consult the treatment and prevention shown in the application."
    )
    c.line(50, 520, 550, 520)

    c.drawString(
        50,
        490,
        "Generated by Smart Farmer AI Disease Detection System"
    )
    c.save()

    return send_file(
        pdf_path,
        as_attachment=True
    )

# ===========================
# LogOut
# ===========================
@app.route("/logout")
def logout():
    session.clear()
    return render_template("index.html")

# ===========================
# History
# ===========================

@app.route("/history")
def history():

    if "logged_in" not in session:
        return redirect(url_for("login"))

    cursor = mysql.connection.cursor()
    cursor.execute("""
        SELECT id,
               disease_name,
               confidence,
               image,
               report_date
        FROM disease_history
        WHERE user_id=%s
        ORDER BY report_date DESC
    """, (session["user_id"],))

    history = cursor.fetchall()

    cursor.close()

    return render_template(
        "history.html",
        fullname=session["fullname"],
        history=history
    )

# ===========================
# Favorit
# ===========================

@app.route("/favorite/<int:history_id>")
def favorite(history_id):

    if "logged_in" not in session:
        return redirect(url_for("login"))

    cursor = mysql.connection.cursor()

    cursor.execute("""
        UPDATE disease_history
        SET favorite=1
        WHERE id=%s
    """, (history_id,))

    mysql.connection.commit()
    cursor.close()
    flash("Report added to Favorites!", "success")
    return redirect(url_for("history"))

# ===========================
# Delete
# ===========================

@app.route("/delete_history/<int:history_id>")
def delete_history(history_id):

    if "logged_in" not in session:
        return redirect(url_for("login"))

    cursor = mysql.connection.cursor()

    cursor.execute("""
        DELETE FROM disease_history
        WHERE id=%s AND user_id=%s
    """, (history_id, session["user_id"]))

    mysql.connection.commit()

    cursor.close()

    flash("Report Deleted Successfully!", "success")

    return redirect(url_for("history"))


# ===========================
# Analytics
# ===========================

@app.route("/analytics")
def analytics():

    if "logged_in" not in session:
        return redirect(url_for("login"))

    cursor = mysql.connection.cursor()

    # Total Predictions
    cursor.execute("SELECT COUNT(*) FROM disease_history")
    total_predictions = cursor.fetchone()[0]

    # Total Users
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    # Pie + Bar Chart Data
    cursor.execute("""
        SELECT disease_name,COUNT(*)
        FROM disease_history
        GROUP BY disease_name
        ORDER BY COUNT(*) DESC
    """)

    diseases = cursor.fetchall()

    labels=[]
    values=[]

    for row in diseases:
        labels.append(row[0])
        values.append(row[1])

    # Most Detected Disease
    if diseases:
        top_disease=diseases[0][0]
    else:
        top_disease="No Data"

    # Monthly Graph

    cursor.execute("""
    SELECT
    DATE_FORMAT(report_date,'%b') AS month,
    COUNT(*) AS total
    FROM disease_history
    GROUP BY
    YEAR(report_date),
    MONTH(report_date),
    DATE_FORMAT(report_date,'%b')
    ORDER BY
    YEAR(report_date),
    MONTH(report_date)
    """)

    months=cursor.fetchall()

    month_labels=[]
    month_values=[]

    for row in months:

        month_labels.append(row[0])

        month_values.append(row[1])

    cursor.close()

    return render_template(

        "analytics.html",

        fullname=session["fullname"],

        total_predictions=total_predictions,

        total_users=total_users,

        total_diseases=len(labels),

        top_disease=top_disease,

        labels=labels,

        values=values,

        month_labels=month_labels,

        month_values=month_values

    )

# ===========================
# Market Price State
# ===========================

@app.route("/market")
def market():

    connection = mysql.connection
    cursor = connection.cursor()

    cursor.execute("""
        SELECT DISTINCT state
        FROM market_prices
        ORDER BY state
    """)

    states = cursor.fetchall()

    cursor.close()

    return render_template(
        "market.html",
        fullname=session["fullname"],
        states=states
    )

# ===========================
# Market Price Distric
# ===========================
@app.route("/get_districts", methods=["POST"])
def get_districts():

    state = request.form.get("state")

    connection = mysql.connection
    cursor = connection.cursor()

    cursor.execute("""
        SELECT DISTINCT district
        FROM market_prices
        WHERE state=%s
        ORDER BY district
    """, (state,))

    districts = cursor.fetchall()

    cursor.close()

    return jsonify(districts)

# ===========================
# Market Price Crop
# ===========================

@app.route("/get_crops", methods=["POST"])
def get_crops():

    state = request.form.get("state")
    district = request.form.get("district")

    connection = mysql.connection
    cursor = connection.cursor()

    cursor.execute("""
        SELECT DISTINCT crop_name
        FROM market_prices
        WHERE state=%s
        AND district=%s
        ORDER BY crop_name
    """, (state, district))

    crops = cursor.fetchall()

    cursor.close()

    return jsonify(crops)

# ===========================
# Market Price Search
# ===========================

@app.route("/search_market", methods=["POST"])
def search_market():

    state = request.form.get("state")
    district = request.form.get("district")
    crop = request.form.get("crop")

    connection = mysql.connection
    cursor = connection.cursor()

    cursor.execute("""
        SELECT crop_name,
               variety,
               market_name,
               min_price,
               max_price,
               modal_price,
               unit,
               price_date
        FROM market_prices
        WHERE state=%s
        AND district=%s
        AND crop_name=%s
        ORDER BY market_name
    """, (state, district, crop))

    data = cursor.fetchall()

    cursor.close()

    return jsonify(data)

# ===========================
# Top Meket Price
# ===========================

@app.route("/top_markets", methods=["POST"])
def top_markets():

    state = request.form.get("state")
    district = request.form.get("district")
    crop = request.form.get("crop")

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT
            market_name,
            MAX(modal_price) AS price
        FROM market_prices
        WHERE state=%s
          AND district=%s
          AND crop_name=%s
        GROUP BY market_name
        ORDER BY price DESC
        LIMIT 5
    """, (state, district, crop))

    data = cursor.fetchall()

    cursor.close()

    return jsonify(data)

# ===========================
# Comparision Meket Select
# ===========================

@app.route("/get_markets", methods=["POST"])
def get_markets():

    state = request.form.get("state")
    
    crop = request.form.get("crop")

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT DISTINCT market_name
        FROM market_prices
        WHERE state=%s
        AND crop_name=%s
        ORDER BY market_name
    """, (state, crop))

    markets = cursor.fetchall()

    cursor.close()

    return jsonify(markets)

# ===========================
# Compare Markets
# ===========================

@app.route("/compare_markets", methods=["POST"])
def compare_markets():

    state = request.form.get("state")
    crop = request.form.get("crop")

    market1 = request.form.get("market1")
    market2 = request.form.get("market2")
    market3 = request.form.get("market3")

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT 
                market_name, 
                MAX(modal_price) AS modal_price
        FROM market_prices
        WHERE state=%s
        AND crop_name=%s
        AND market_name IN (%s,%s,%s)
        GROUP BY market_name
    """,(state,crop,market1,market2,market3))

    rows = cursor.fetchall()

    print(rows)

    if len(rows) == 0:

        return jsonify({

        "best_market": None,
        "difference": []

    })

    cursor.close()

    # Convert to list
    markets = []

    for row in rows:

        markets.append({

            "market":row[0],
            "price":int(row[1])

        })

    # Highest Market
    best_market = max(markets,key=lambda x:x["price"])

    # Difference
    difference = []

    for m in markets:

        if m["market"] != best_market["market"]:

            difference.append({

                "market":m["market"],
                "diff":best_market["price"]-m["price"]

            })

    return jsonify({

        "best_market":best_market,

        "difference":difference

    })

# ==========================================
# AI Recommendation
# ==========================================
@app.route("/ai_recommendation", methods=["POST"])
def ai_recommendation():

    try:

        state = request.form.get("state")
        district = request.form.get("district")
        crop = request.form.get("crop")

        print("STATE:", state)
        print("DISTRICT:", district)
        print("CROP:", crop)

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT market_name, modal_price
            FROM market_prices
            WHERE state=%s
            AND district=%s
            AND crop_name=%s
            ORDER BY modal_price DESC
            LIMIT 1
        """, (state, district, crop))

        current = cursor.fetchone()
        print("CURRENT:", current)

        cursor.execute("""
            SELECT market_name, MAX(modal_price)
            FROM market_prices
            WHERE state=%s
            AND crop_name=%s
            GROUP BY market_name
            ORDER BY MAX(modal_price) DESC
            LIMIT 1
        """, (state, crop))

        best = cursor.fetchone()
        print("BEST:", best)

        cursor.close()

        if current is None or best is None:
            return jsonify({"status": "error", "message": "No market data found"})

        difference = int(best[1]) - int(current[1])

        return jsonify({
            "current_market": current[0],
            "current_price": int(current[1]),
            "best_market": best[0],
            "highest_price": int(best[1]),
            "difference": difference,
            
        })

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"status": "error", "message": str(e)}), 500

# ==========================================
# Calculate Profit
# ==========================================
@app.route("/calculate_profit", methods=["POST"])
def calculate_profit():

    try:

        difference = int(request.form.get("difference", 0))
        quantity = int(request.form.get("quantity", 0))

        profit = difference * quantity

        if difference >= 150:
            suggestion = "✅ Sell in Best Market"
            reason = f"Price is ₹{difference} higher than your current market. Selling there can maximize your profit."
        elif difference >= 50:
            suggestion = "🟡 Good Opportunity"
            reason = f"You can earn around ₹{difference} extra per quintal by selling in the best market."
        else:
            suggestion = "🔵 Sell in Nearest Market"
            reason = "Price difference is very small. Transportation cost may reduce your profit."
        return jsonify({
            "profit": profit,
            "suggestion": suggestion,
            "reason":reason
        })

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"status": "error", "message": str(e)}), 500


# ==========================================
# Best Selling Time
# ==========================================

@app.route("/best_selling_time", methods=["POST"])
def best_selling_time():

    state=request.form.get("state")
    crop=request.form.get("crop")

    cursor=mysql.connection.cursor()

    cursor.execute("""

        SELECT AVG(modal_price)

        FROM market_prices

        WHERE state=%s
        AND crop_name=%s

    """,(state,crop))

    average=cursor.fetchone()[0]

    cursor.execute("""

        SELECT MAX(modal_price)

        FROM market_prices

        WHERE state=%s
        AND crop_name=%s

    """,(state,crop))

    highest=cursor.fetchone()[0]

    cursor.close()

    if highest-average>150:

        trend="📈 Increasing"
        time="Wait 1-2 Days"
        advice="Prices are increasing. Wait before selling."

    elif highest-average>50:

        trend="🟡 Stable"
        time="Sell Tomorrow"
        advice="Market is stable. Selling tomorrow may give better returns."

    else:

        trend="📉 Falling"
        time="Sell Today"
        advice="Prices may decrease. Sell today."

    return jsonify({

        "current_price":int(average),
        "expected_price":int(highest),
        "trend":trend,
        "time":time,
        "advice":advice

    })

# ==========================================
# Chatbot Page
# ==========================================

@app.route("/chatbot")
def chatbot():

    if "fullname" not in session:
        return redirect(url_for("login"))

    return render_template(
        "chatbot.html",
        fullname=session["fullname"]
    )

# ===========================
# Chat API
# ===========================

@app.route("/chat", methods=["GET","POST"])
def chat():

    if request.method == "GET":
        return "Smart Farmer AI Chat API Running"
     
    try:
        # Check image
        image = request.files.get("image")

        if image:
            user_message = request.form.get("message", "").strip().lower()

            filename = secure_filename(image.filename)

            upload_folder = "static/uploads"
            os.makedirs(upload_folder, exist_ok=True)

            path = os.path.join(upload_folder, filename)

            image.save(path)

            disease = predict_disease(path)

            return jsonify({
                "status": "success",
                "reply": disease
            })
        data = request.get_json()
    

        if not data:
            return jsonify({
                "status":"error",
                "reply":"No data received"
            })
        user_message = data.get("message", "").strip().lower()

        quick_button_map={
             "🌾 crop advice": "crop advice",
            "crop advice": "crop advice",

            "🐛 disease": "plant disease",
            "disease": "plant disease",

            "🌦 weather": "weather",
            "weather": "weather",

            "💰 market price": "market price",
            "market price": "market price",

            "🌱 fertilizer": "fertilizer recommendation",
            "fertilizer": "fertilizer recommendation",

            "🚜 government scheme": "government scheme",
            "government scheme": "government scheme"

        }
        if user_message in quick_button_map:
            user_message = quick_button_map[user_message]

        # Detect Intent
        intent = intent_engine.detect_intent(user_message)

        # Detect Language
        language = language_engine.detect_language(user_message)

        # Search Knowledge Base
        knowledge = knowledge_engine.search(intent, user_message)

        # Generate Final Reply
        reply = response_engine.generate(
            intent,
            knowledge,
            language
        )
        if "user_id" in session:

          save_chat(

             session["user_id"],

              user_message,

              reply

        )

        return jsonify({

            "status": "success",

            "intent": intent,

            "language": language,

            "reply": reply

        })

    except Exception as e:

        return jsonify({

            "status": "error",

            "reply": str(e)

        })

# ===========================
# chat history
# ===========================
@app.route("/chat_history")
def chat_history():

    if "logged_in" not in session:

        return jsonify([])

    cur = mysql.connection.cursor()

    cur.execute("""

        SELECT id,title

        FROM chat_history

        WHERE user_id=%s

        ORDER BY id DESC

    """,(session["user_id"],))

    rows = cur.fetchall()

    cur.close()

    history=[]

    for row in rows:

        history.append({

            "id":row[0],

            "title":row[1]

        })

    return jsonify(history)

# ==========================================
# chat history delet
# ==========================================
@app.route("/chat_history/delete/<int:id>",methods=["POST"])
def delete_chat_history(id):

    cur = mysql.connection.cursor()

    cur.execute("""

        DELETE FROM chat_history
        WHERE id=%s
    """,(id,))

    mysql.connection.commit()

    cur.close()

    return jsonify({

        "status":"success"

    })

# ===========================
# Image upload in chatbot
# ===========================
from utils.disease_predictor import predict_disease
import os

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/detect_disease", methods=["POST"])
def detect_disease():

    if "image" not in request.files:

        return jsonify({
            "status": "error",
            "message": "No image uploaded"
        })

    file = request.files["image"]

    filepath = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(filepath)

    disease, confidence = predict_disease(filepath)

    solution = DISEASE_INFO.get(
        disease,
        {
            "solution": "No solution available."
        }
    )["solution"]

    return jsonify({

        "status": "success",

        "disease": disease,

        "confidence": confidence,

        "solution": solution

    })

# ==========================================
# Disease Prediction API
# ==========================================

from werkzeug.utils import secure_filename
import os

@app.route("/predict_disease", methods=["POST"])
def predict_disease_route():

    try:

        image = request.files.get("image")

        if image is None:

            return jsonify({

                "status": "error",

                "reply": "Please upload an image."

            })

        # Upload Folder
        upload_folder = "static/uploads"

        os.makedirs(upload_folder, exist_ok=True)

        filename = secure_filename(image.filename)

        image_path = os.path.join(upload_folder, filename)

        image.save(image_path)

        # AI Prediction
        result = predict_disease(image_path)

        return jsonify({

            "status": "success",

            "reply": result

        })

    except Exception as e:

        return jsonify({

            "status": "error",

            "reply": str(e)

        })

# ==========================================
# Government Schemes Page
# ==========================================

@app.route("/government_schemes")
def government_schemes():

    if "fullname" not in session:
        return redirect(url_for("login"))

    with open("knowledge/scheme_data.json", "r", encoding="utf-8") as f:
        schemes = json.load(f)

    return render_template(
        "government_schemes.html",
        fullname=session["fullname"],
        schemes=schemes
    )

# ===========================
# NearBy center or office
# ===========================
@app.route("/nearby_center")
def nearby_centers():

    if "logged_in" not in session:
        return redirect(url_for("login"))

    return render_template(
        "nearby_centers.html",
        fullname=session["fullname"]
    )


# ==========================================
# Smart Farming Calendar
# ==========================================

@app.route("/farming_calendar")
def clander():

    if "fullname" not in session:
        return redirect(url_for("login"))

    months = [

        {
            "month":"January",
            "crop":"Wheat, Mustard",
            "harvest":"Potato",
            "fertilizer":"Urea",
            "irrigation":"Light Irrigation",
            "weather":"Cold & Dry",
            "tip":"Best month for wheat cultivation."
        },

        {
            "month":"February",
            "crop":"Vegetables",
            "harvest":"Mustard",
            "fertilizer":"DAP",
            "irrigation":"Regular Irrigation",
            "weather":"Cool",
            "tip":"Maintain soil moisture and monitor pests."
        },

        {
            "month":"March",
            "crop":"Maize",
            "harvest":"Wheat",
            "fertilizer":"NPK",
            "irrigation":"Medium Irrigation",
            "weather":"Warm",
            "tip":"Harvest wheat on time."
        },

        {
            "month":"April",
            "crop":"Groundnut",
            "harvest":"Vegetables",
            "fertilizer":"Compost",
            "irrigation":"Frequent Irrigation",
            "weather":"Hot",
            "tip":"Increase irrigation due to rising temperature."
        },

        {
            "month":"May",
            "crop":"Cotton",
            "harvest":"Groundnut",
            "fertilizer":"Organic Fertilizer",
            "irrigation":"High Irrigation",
            "weather":"Very Hot",
            "tip":"Use mulch to reduce water loss."
        },

        {
            "month":"June",
            "crop":"Paddy",
            "harvest":"Maize",
            "fertilizer":"Nitrogen",
            "irrigation":"Rain-fed",
            "weather":"Monsoon",
            "tip":"Ideal month for paddy transplantation."
        },

        {
            "month":"July",
            "crop":"Paddy",
            "harvest":"-",
            "fertilizer":"Urea",
            "irrigation":"Heavy Rain",
            "weather":"Rainy",
            "tip":"Avoid spraying pesticides before rainfall."
        },

        {
            "month":"August",
            "crop":"Paddy",
            "harvest":"Vegetables",
            "fertilizer":"Potash",
            "irrigation":"Rain-fed",
            "weather":"Rainy",
            "tip":"Monitor fungal diseases."
        },

        {
            "month":"September",
            "crop":"Mustard",
            "harvest":"Paddy",
            "fertilizer":"DAP",
            "irrigation":"Medium",
            "weather":"Pleasant",
            "tip":"Prepare land for Rabi crops."
        },

        {
            "month":"October",
            "crop":"Wheat",
            "harvest":"Rice",
            "fertilizer":"Compost",
            "irrigation":"Low",
            "weather":"Cool",
            "tip":"Excellent month for wheat sowing."
        },

        {
            "month":"November",
            "crop":"Potato",
            "harvest":"Mustard",
            "fertilizer":"NPK",
            "irrigation":"Regular",
            "weather":"Cold",
            "tip":"Protect potato from frost."
        },

        {
            "month":"December",
            "crop":"Peas",
            "harvest":"Potato",
            "fertilizer":"Organic",
            "irrigation":"Low",
            "weather":"Winter",
            "tip":"Use organic manure for better soil."
        }

    ]

    return render_template(
        "calendar.html",
        fullname=session["fullname"],
        months=months
    )

# =====================================================
# AI Crop Recommendation Information Page
# =====================================================

@app.route("/crop_recommendation")
def crop_recommendation():

    # Check if user is logged in
    if "fullname" not in session:
        return redirect(url_for("login"))

    return render_template(
        "crop_recommendation.html",
        fullname=session["fullname"]
    )

# ===========================
# AI form page
# ===========================
# AI Form Page
@app.route("/ai_recommendation_form")
def ai_recommendation_form():

    if "fullname" not in session:
        return redirect(url_for("login"))

    return render_template(
        "ai_recommendation_form.html",
        fullname=session["fullname"]
    )

# ===========================
# Predict crop 
# ===========================

@app.route("/predict_crop", methods=["POST"])
def predict_crop():

    if "fullname" not in session:
        return redirect(url_for("login"))

    # Get form data
    nitrogen = request.form.get("nitrogen")
    phosphorus = request.form.get("phosphorus")
    potassium = request.form.get("potassium")
    temperature = request.form.get("temperature")
    humidity = request.form.get("humidity")
    ph = request.form.get("ph")
    rainfall = request.form.get("rainfall")

    # Temporary result
    crop = "Rice"

     # ✅ ADD THIS HERE
    session["report"] = {
        "fullname": session["fullname"],
        "crop": crop,
        "temperature": temperature,
        "humidity": humidity,
        "rainfall": rainfall,
        "ph": ph,
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium
    }
    
    return render_template(
        "prediction_result.html",
        fullname=session["fullname"],
        crop=crop,
        nitrogen=nitrogen,
        phosphorus=phosphorus,
        potassium=potassium,
        temperature=temperature,
        humidity=humidity,
        ph=ph,
        rainfall=rainfall
    )

# ===========================
# download pdf from Ai recomendation
# ===========================
@app.route("/download_report")
def download_report():

    if "report" not in session:
        return "No report available."

    data = session["report"]
    report_date = datetime.now().strftime("%d-%m-%Y %H:%M")

    report_id = f"SFA-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>🌾 Smart Farmer Assistant</b>", styles["Title"]))
    story.append(Paragraph("<b>AI Crop Recommendation Report</b>", styles["Heading2"]))
    story.append(Spacer(1, 20))

    story.append(Paragraph(f"<b>Farmer Name:</b> {data['fullname']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Recommended Crop:</b> {data['crop']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Report Date:</b> {report_date}", styles["Normal"]))
    story.append(Paragraph(f"<b>Report ID:</b> {report_id}", styles["Normal"]))


    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>Farm Parameters</b>", styles["Heading2"]))

    story.append(Paragraph(f"Temperature : {data['temperature']} °C", styles["Normal"]))
    story.append(Paragraph(f"Humidity : {data['humidity']} %", styles["Normal"]))
    story.append(Paragraph(f"Rainfall : {data['rainfall']} mm", styles["Normal"]))
    story.append(Paragraph(f"Soil pH : {data['ph']}", styles["Normal"]))
    story.append(Paragraph(f"Nitrogen : {data['nitrogen']}", styles["Normal"]))
    story.append(Paragraph(f"Phosphorus : {data['phosphorus']}", styles["Normal"]))
    story.append(Paragraph(f"Potassium : {data['potassium']}", styles["Normal"]))

    story.append(Spacer(1, 20))

    story.append(Paragraph("<b>🤖 AI Recommendation</b>", styles["Heading2"]))
    story.append(
        Paragraph(
            f"The AI recommends cultivating <b>{data['crop']}</b> because the provided soil nutrients and weather conditions are highly suitable.",
            styles["Normal"],
        )
    )

    # ==========================
    # Professional Footer
    # ==========================

    story.append(Spacer(1, 30))

    story.append(
        Paragraph(
            "<b>Generated by Smart Farmer Assistant</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            "AI-Powered Agriculture Advisory System",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "This report has been generated automatically using Artificial Intelligence based on the information provided by the farmer.",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "<font color='green'><b>Disclaimer:</b></font> "
            "This recommendation is intended for guidance only. "
            "Please consult your local Agriculture Officer or Krishi Vigyan Kendra (KVK) before making major farming decisions.",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(Paragraph("<b>🧪 Fertilizer Recommendation</b>", styles["Heading2"]))
    story.append(Paragraph("Apply balanced NPK fertilizer during early crop growth.", styles["Normal"]))

    story.append(Spacer(1, 15))

    story.append(Paragraph("<b>💧 Irrigation Recommendation</b>", styles["Heading2"]))
    story.append(Paragraph("Maintain moderate irrigation according to rainfall and soil moisture.", styles["Normal"]))

    doc.build(story)

    buffer.seek(0)

    
     
    return send_file(
        buffer,
        as_attachment=True,
        download_name="AI_Crop_Recommendation_Report.pdf",
        mimetype="application/pdf",
    )

# ==========================================
# SOIL HEALTH LANDING PAGE
# ==========================================

@app.route("/soil_health")
def soil_health():

    if "fullname" not in session:
        return redirect("/login")

    return render_template(
        "soil_health.html",
        fullname=session["fullname"]
    )


# ==========================================
# SOIL HEALTH FORM
# ==========================================

@app.route("/soil_health_form")
def soil_health_form():

    if "fullname" not in session:
        return redirect("/login")

    return render_template(
        "soil_health_form.html",
        fullname=session["fullname"]
    )


# ==========================================
# ANALYZE SOIL
# ==========================================

@app.route("/analyze_soil", methods=["POST"])
def analyze_soil():

    if "fullname" not in session:
        return redirect("/login")

    # -----------------------------
    # Read Form Data
    # -----------------------------

    nitrogen = float(request.form["nitrogen"])
    phosphorus = float(request.form["phosphorus"])
    potassium = float(request.form["potassium"])

    ph = float(request.form["ph"])

    organic_carbon = float(request.form["organic_carbon"])

    moisture = float(request.form["moisture"])

    iron = float(request.form["iron"])
    zinc = float(request.form["zinc"])
    copper = float(request.form["copper"])
    boron = float(request.form["boron"])
    calcium = float(request.form["calcium"])
    magnesium = float(request.form["magnesium"])
    sulfur = float(request.form["sulfur"])

    temperature = float(request.form["temperature"])
    rainfall = float(request.form["rainfall"])


    # =====================================
    # N STATUS
    # =====================================

    if nitrogen < 40:
        nitrogen_status = "Low"
    elif nitrogen < 80:
        nitrogen_status = "Medium"
    else:
        nitrogen_status = "High"


    # =====================================
    # P STATUS
    # =====================================

    if phosphorus < 20:
        phosphorus_status = "Low"
    elif phosphorus < 50:
        phosphorus_status = "Medium"
    else:
        phosphorus_status = "High"


    # =====================================
    # K STATUS
    # =====================================

    if potassium < 40:
        potassium_status = "Low"
    elif potassium < 80:
        potassium_status = "Medium"
    else:
        potassium_status = "High"


    # =====================================
    # Soil Score
    # =====================================

    score = 100

    if nitrogen < 40:
        score -= 10

    if phosphorus < 20:
        score -= 10

    if potassium < 40:
        score -= 10

    if ph < 6 or ph > 8:
        score -= 15

    if organic_carbon < 0.5:
        score -= 10

    if moisture < 30:
        score -= 10

    soil_score = max(score, 0)


    # =====================================
    # Soil Status
    # =====================================

    if soil_score >= 85:
        soil_status = "Excellent Soil"

    elif soil_score >= 70:
        soil_status = "Good Soil"

    elif soil_score >= 50:
        soil_status = "Average Soil"

    else:
        soil_status = "Poor Soil"


    # =====================================
    # AI Recommendation
    # =====================================

    recommendation = []

    if nitrogen < 40:
        recommendation.append("Increase Nitrogen fertilizer.")

    if phosphorus < 20:
        recommendation.append("Apply DAP fertilizer.")

    if potassium < 40:
        recommendation.append("Increase Potash fertilizer.")

    if ph < 6:
        recommendation.append("Apply Lime to increase soil pH.")

    if ph > 8:
        recommendation.append("Use Gypsum to reduce soil alkalinity.")

    if organic_carbon < 0.5:
        recommendation.append("Use Organic Compost.")

    if moisture < 30:
        recommendation.append("Increase Irrigation.")

    if len(recommendation) == 0:
        recommendation.append(
            "Excellent Soil. Continue current farming practices."
        )

    ai_recommendation = " ".join(recommendation)


    # =====================================
    # Save Report
    # =====================================

    session["soil_report"] = {

        "fullname": session["fullname"],

        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,

        "ph": ph,
        "organic_carbon": organic_carbon,
        "moisture": moisture,

        "iron": iron,
        "zinc": zinc,
        "copper": copper,
        "boron": boron,
        "calcium": calcium,
        "magnesium": magnesium,
        "sulfur": sulfur,

        "temperature": temperature,
        "rainfall": rainfall,

        "soil_score": soil_score,
        "soil_status": soil_status,

        "nitrogen_status": nitrogen_status,
        "phosphorus_status": phosphorus_status,
        "potassium_status": potassium_status,

        "ai_recommendation": ai_recommendation

    }


    return render_template(

        "soil_health_result.html",

        fullname=session["fullname"],

        nitrogen=nitrogen,
        phosphorus=phosphorus,
        potassium=potassium,

        nitrogen_status=nitrogen_status,
        phosphorus_status=phosphorus_status,
        potassium_status=potassium_status,

        ph=ph,
        organic_carbon=organic_carbon,
        moisture=moisture,

        iron=iron,
        zinc=zinc,
        copper=copper,
        boron=boron,
        calcium=calcium,
        magnesium=magnesium,
        sulfur=sulfur,

        temperature=temperature,
        rainfall=rainfall,

        soil_score=soil_score,
        soil_status=soil_status,

        ai_recommendation=ai_recommendation

    )

# ===========================
# Download pdf Soil_Report
# ===========================

@app.route("/download_soil_report")
def download_soil_report():

    if "soil_report" not in session:
        return "No Soil Report Available."

    data = session["soil_report"]

    report_date = datetime.now().strftime("%d-%m-%Y %H:%M")
    report_id = f"SHR-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    # ==========================================
    # Header
    # ==========================================

    story.append(
        Paragraph(
            "<b>🌱 Smart Farmer Assistant</b>",
            styles["Title"]
        )
    )

    story.append(
        Paragraph(
            "<b>AI Soil Health Analysis Report</b>",
            styles["Heading2"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            f"<b>Report Date :</b> {report_date}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Report ID :</b> {report_id}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Farmer Name :</b> {data['fullname']}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    # ==========================================
    # Soil Parameters
    # ==========================================

    story.append(
        Paragraph(
            "<b>🧪 Soil Parameters</b>",
            styles["Heading2"]
        )
    )

    story.append(Paragraph(f"Nitrogen : {data['nitrogen']}", styles["Normal"]))
    story.append(Paragraph(f"Phosphorus : {data['phosphorus']}", styles["Normal"]))
    story.append(Paragraph(f"Potassium : {data['potassium']}", styles["Normal"]))
    story.append(Paragraph(f"Soil pH : {data['ph']}", styles["Normal"]))
    story.append(Paragraph(f"Organic Carbon : {data['organic_carbon']} %", styles["Normal"]))
    story.append(Paragraph(f"Moisture : {data['moisture']} %", styles["Normal"]))
    story.append(Paragraph(f"Temperature : {data['temperature']} °C", styles["Normal"]))
    story.append(Paragraph(f"Rainfall : {data['rainfall']} mm", styles["Normal"]))

    story.append(Spacer(1, 20))

    # ==========================================
    # Micronutrients
    # ==========================================

    story.append(
        Paragraph(
            "<b>🧬 Micronutrients</b>",
            styles["Heading2"]
        )
    )

    story.append(Paragraph(f"Iron : {data['iron']}", styles["Normal"]))
    story.append(Paragraph(f"Zinc : {data['zinc']}", styles["Normal"]))
    story.append(Paragraph(f"Copper : {data['copper']}", styles["Normal"]))
    story.append(Paragraph(f"Boron : {data['boron']}", styles["Normal"]))
    story.append(Paragraph(f"Calcium : {data['calcium']}", styles["Normal"]))
    story.append(Paragraph(f"Magnesium : {data['magnesium']}", styles["Normal"]))
    story.append(Paragraph(f"Sulfur : {data['sulfur']}", styles["Normal"]))

    story.append(Spacer(1, 20))

    # ==========================================
    # Soil Quality
    # ==========================================

    story.append(
        Paragraph(
            "<b>⭐ Soil Quality</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            f"Soil Quality Score : <b>{data['soil_score']}%</b>",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Soil Status : <b>{data['soil_status']}</b>",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    # ==========================================
    # AI Recommendation
    # ==========================================

    story.append(
        Paragraph(
            "<b>🤖 AI Recommendation</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            data["ai_recommendation"],
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 25))

    # ==========================================
    # Footer
    # ==========================================

    story.append(
        Paragraph(
            "<b>Generated by Smart Farmer Assistant</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            "AI-Powered Agriculture Advisory System",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "This report has been generated automatically using Artificial Intelligence based on the soil parameters provided by the farmer.",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "<b>Disclaimer:</b> Please consult your local Agriculture Officer before applying fertilizers or changing farming practices.",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 10))

    story.append(
        Paragraph(
            "© 2026 Smart Farmer Assistant | All Rights Reserved",
            styles["Normal"]
        )
    )

    doc.build(story)

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="Soil_Health_Report.pdf",
        mimetype="application/pdf"
    )

# ==========================================
# FARMER PROFILE
# ==========================================

@app.route("/farmer_profile")
def farmer_profile():

    if "fullname" not in session:
        return redirect("/login")

    return render_template(

        "farmer_profile.html",

        fullname=session.get("fullname", "Farmer"),

        email=session.get("email", "farmer@gmail.com"),

        mobile=session.get("mobile", "+91 XXXXXXXXXX"),

        address=session.get("address", "Not Available"),

        state=session.get("state", "Jharkhand"),

        district=session.get("district", "Dhanbad"),

        farm_size=session.get("farm_size", 5),

        preferred_crop=session.get("preferred_crop", "Rice"),

        soil_type=session.get("soil_type", "Loamy Soil"),

        irrigation=session.get("irrigation", "Drip Irrigation"),

        experience=session.get("experience", 8),

        total_prediction=session.get("total_prediction", 12),

        soil_score=session.get("soil_score", 89),

        expected_profit=session.get("expected_profit", "₹1,25,000"),

        farm_status=session.get("farm_status", "Excellent")

    )

# ===========================
# save farmer profile
# ===========================
@app.route("/save_farmer_profile", methods=["POST"])
def save_farmer_profile():

    session["fullname"] = request.form["fullname"]
    session["email"] = request.form["email"]
    session["mobile"] = request.form["mobile"]
    session["address"] = request.form["address"]
    session["state"] = request.form["state"]
    session["district"] = request.form["district"]

    session["farm_size"] = request.form["farm_size"]
    session["preferred_crop"] = request.form["preferred_crop"]
    session["soil_type"] = request.form["soil_type"]
    session["irrigation"] = request.form["irrigation"]
    session["experience"] = request.form["experience"]

    return redirect("/farmer_profile")
# ===========================
# user edite there name or address
# ===========================
@app.route("/edit_farmer_profile")
def edit_farmer_profile():

    if "fullname" not in session:
        return redirect("/login")

    return render_template(
        "edit_farmer_profile.html",

        fullname=session.get("fullname", ""),
        email=session.get("email", ""),
        mobile=session.get("mobile", ""),
        address=session.get("address", ""),
        state=session.get("state", ""),
        district=session.get("district", ""),
        farm_size=session.get("farm_size", ""),
        preferred_crop=session.get("preferred_crop", ""),
        soil_type=session.get("soil_type", ""),
        irrigation=session.get("irrigation", ""),
        experience=session.get("experience", "")
    )

# ===========================
# Download pdf for Farmer profile
# ===========================
@app.route("/download_farmer_profile")
def download_farmer_profile():

    if "fullname" not in session:
        return redirect("/login")

    report_date = datetime.now().strftime("%d-%m-%Y %H:%M")
    report_id = f"FP-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    # ===============================
    # HEADER
    # ===============================

    story.append(
        Paragraph(
            "<b>👨‍🌾 Smart Farmer Assistant</b>",
            styles["Title"]
        )
    )

    story.append(
        Paragraph(
            "<b>Farmer Profile Report</b>",
            styles["Heading2"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            f"<b>Report Date :</b> {report_date}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Report ID :</b> {report_id}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    # ===============================
    # PERSONAL DETAILS
    # ===============================

    story.append(
        Paragraph(
            "<b>👤 Personal Information</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            f"Full Name : {session.get('fullname','-')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Email : {session.get('email','-')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Mobile : {session.get('mobile','-')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Address : {session.get('address','-')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"State : {session.get('state','-')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"District : {session.get('district','-')}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    # ===============================
    # FARM DETAILS
    # ===============================

    story.append(
        Paragraph(
            "<b>🚜 Farm Information</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            f"Farm Size : {session.get('farm_size','-')} Acres",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Preferred Crop : {session.get('preferred_crop','-')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Soil Type : {session.get('soil_type','-')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Irrigation : {session.get('irrigation','-')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Experience : {session.get('experience','-')} Years",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    # ===============================
    # AI SUMMARY
    # ===============================

    story.append(
        Paragraph(
            "<b>🤖 AI Farm Summary</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            f"Crop Predictions : {session.get('total_prediction',0)}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Soil Score : {session.get('soil_score',0)} %",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Expected Profit : {session.get('expected_profit','₹0')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Farm Status : {session.get('farm_status','Good')}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 25))

    # ===============================
    # FOOTER
    # ===============================

    story.append(
        Paragraph(
            "<b>Generated by Smart Farmer Assistant</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            "AI Powered Agriculture Management Platform",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "This report contains farmer profile information maintained inside Smart Farmer Assistant.",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "<b>© 2026 Smart Farmer Assistant | All Rights Reserved</b>",
            styles["Normal"]
        )
    )

    doc.build(story)

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="Farmer_Profile_Report.pdf",
        mimetype="application/pdf"
    )

# ==========================================
# USER GUIDE
# ==========================================

@app.route("/user_guide")
def user_guide():

    return render_template("user_guide.html")

# ==========================================
# CONTACT PAGE
# ==========================================

@app.route("/contact")
def contact():

    return render_template("contact.html")
# ===========================
# User Guid Ai crop recomendation
# ===========================
@app.route("/guide_crop_recommendation")
def guide_crop_recommendation():
    return render_template("guide_crop_recommendation.html")

# ===========================
# User Guid Ai crop recomendation
# ===========================
@app.route("/guide_soil_health")
def guide_soil_health():

    return render_template("guide_soil_health.html")

# ==========================================
# CROP DISEASE DETECTION GUIDE
# ==========================================

@app.route("/guide_disease_detection")
def guide_disease_detection():

    return render_template("guide_disease_detection.html")
# ==========================================
# WEATHER DASHBOARD GUIDE
# ==========================================

@app.route("/weather_guide")
def guide_weather_dashboard():

    return render_template("/weather_guide.html")

# ===============================
# Farming Calendar Guide
# ===============================

@app.route("/guide_calendar")
def guide_calendar():
    return render_template("guide_calendar.html")

# ===========================
# Market Price using Steps 
# ===========================
@app.route("/guide_market_price")
def guide_market_price():
    return render_template("guide_market_price.html")

# ===========================
# Mrket Traind using Steps 
# ===========================
@app.route("/market_guide")
def guide_market_trends():
    return render_template("market_guide.html")
# ===========================
# AI chatbot usease Step
# ===========================
@app.route("/botguide")
def guide_chatbot():
    return render_template("botguide.html")

# ===========================
# AI chatbot usease Step
# ===========================
@app.route("/guide_government_schemes")
def guide_government_schemes():
    return render_template("guide_government_schemes.html")

# ===========================
# NearBy center usease Step
# ===========================
@app.route("/guide_agriculture_centers")
def guide_agriculture_centers():
    return render_template("guide_agriculture_centers.html")

# ===========================
# history usease Step
# ===========================
@app.route("/guide_disease_history")
def guide_disease_history():
    return render_template("guide_disease_history.html")

# ===========================
# inventory
# ===========================
from MySQLdb.cursors import DictCursor

@app.route("/inventory")
def inventory():

    cursor = mysql.connection.cursor(DictCursor)

    cursor.execute("SELECT * FROM inventory ORDER BY id DESC")
    inventory = cursor.fetchall()

    cursor.execute("""
        SELECT *
        FROM inventory
        WHERE status='Low Stock'
        OR quantity<=5
    """)
    low_stock = cursor.fetchall()

    cursor.close()

    return render_template(
        "inventory.html",
        inventory=inventory,
        low_stock=low_stock
    )

   
# ===========================
# Inventort Save button
# ===========================
@app.route("/save_inventory", methods=["POST"])
def save_inventory():

    item_name = request.form["item_name"]
    category = request.form["category"]
    quantity = request.form["quantity"]
    unit = request.form["unit"]
    status = request.form["status"]

    fullname = session.get("fullname", "Unknown")

    cursor = mysql.connection.cursor()

    cursor.execute("""
        INSERT INTO inventory
        (fullname, item_name, category, quantity, unit, status)

        VALUES (%s,%s,%s,%s,%s,%s)
    """, (
        fullname,
        item_name,
        category,
        quantity,
        unit,
        status
    ))

    mysql.connection.commit()
    cursor.close()

    return redirect("/inventory")

# ===========================
# Inventoery  Delete button
# ===========================
@app.route("/delete_inventory/<int:id>")
def delete_inventory(id):

    cursor = mysql.connection.cursor()

    cursor.execute(
        "DELETE FROM inventory WHERE id=%s",
        (id,)
    )

    mysql.connection.commit()

    cursor.close()

    return redirect("/inventory")
# ===========================
# Inventory Edite button
# ===========================
from MySQLdb.cursors import DictCursor

@app.route("/edit_inventory/<int:id>")
def edit_inventory(id):

    cursor = mysql.connection.cursor(DictCursor)

    cursor.execute(
        "SELECT * FROM inventory WHERE id=%s",
        (id,)
    )

    item = cursor.fetchone()

    cursor.close()

    return render_template(
        "edit_inventory.html",
        item=item
    )
# ===========================
# Edite Inventory Save Button
# ===========================
@app.route("/update_inventory/<int:id>", methods=["POST"])
def update_inventory(id):

    item_name = request.form["item_name"]
    category = request.form["category"]
    quantity = request.form["quantity"]
    unit = request.form["unit"]
    status = request.form["status"]

    cursor = mysql.connection.cursor()

    cursor.execute("""
        UPDATE inventory
        SET
            item_name=%s,
            category=%s,
            quantity=%s,
            unit=%s,
            status=%s
        WHERE id=%s
    """, (
        item_name,
        category,
        quantity,
        unit,
        status,
        id
    ))

    mysql.connection.commit()
    cursor.close()

    return redirect("/inventory")

# ===========================
# Download Inventory Report
# ===========================
@app.route("/download_inventory_report")
def download_inventory_report():

    cursor = mysql.connection.cursor()

    cursor.execute("""
        SELECT item_name, category, quantity, unit, status
        FROM inventory
        ORDER BY id DESC
    """)
    inventory = cursor.fetchall()

    cursor.execute("""
        SELECT item_name, quantity, unit
        FROM inventory
        WHERE status='Low Stock'
        OR quantity<=5
    """)
    low_stock = cursor.fetchall()

    cursor.execute("""
        SELECT COUNT(*)
        FROM inventory
    """)
    total_items = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM inventory
        WHERE status='Available'
    """)
    available = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM inventory
        WHERE status='Low Stock'
    """)
    low = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM inventory
        WHERE status='Out of Stock'
    """)
    out = cursor.fetchone()[0]

    cursor.close()

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    title = styles["Title"]
    title.alignment = TA_CENTER

    heading = styles["Heading2"]

    normal = styles["BodyText"]

    elements = []

    # ================= LOGO =================

    

    # ================= TITLE =================

    elements.append(
        Paragraph(
            "🌱 SMART FARMER ASSISTANT",
            title
        )
    )

    elements.append(
        Paragraph(
            "Inventory Management Report",
            heading
        )
    )

    elements.append(Spacer(1,12))

    # ================= FARMER DETAILS =================

    now = datetime.now()

    elements.append(
        Paragraph(
            f"<b>Farmer Name :</b> {session.get('fullname','N/A')}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Email :</b> {session.get('email','N/A')}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Mobile :</b> {session.get('mobile','N/A')}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Address :</b> {session.get('address','N/A')}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Location :</b> {session.get('district','')} , {session.get('state','')}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Date :</b> {now.strftime('%d %B %Y')}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Time :</b> {now.strftime('%I:%M %p')}",
            normal
        )
    )

    elements.append(Spacer(1,20))

    # ================= AI SUMMARY =================

    elements.append(
        Paragraph(
            "🤖 AI Inventory Summary",
            heading
        )
    )

    if low_stock:

        for item in low_stock:

            elements.append(

                Paragraph(

                    f"⚠ {item[0]} has only {item[1]} {item[2]} remaining.",

                    normal

                )

            )

    else:

        elements.append(

            Paragraph(

                "✅ Excellent! No Low Stock Items Found.",

                normal

            )

        )

    elements.append(Spacer(1,20))

    # ================= STATISTICS =================

    elements.append(
        Paragraph(
            "📊 Inventory Statistics",
            heading
        )
    )

    stats = [

        ["Total Items", total_items],

        ["Available", available],

        ["Low Stock", low],

        ["Out of Stock", out]

    ]

    stat_table = Table(stats)

    stat_table.setStyle(TableStyle([

        ("GRID",(0,0),(-1,-1),1,colors.black),

        ("BACKGROUND",(0,0),(0,-1),colors.lightgreen),

        ("BACKGROUND",(1,0),(1,-1),colors.beige),

        ("ALIGN",(0,0),(-1,-1),"CENTER"),

        ("FONTNAME",(0,0),(-1,-1),"Helvetica-Bold")

    ]))

    elements.append(stat_table)

    elements.append(Spacer(1,20))

    # ================= INVENTORY TABLE =================

    elements.append(
        Paragraph(
            "📦 Inventory Records",
            heading
        )
    )

    data = [[

        "Item",

        "Category",

        "Qty",

        "Unit",

        "Status"

    ]]

    for row in inventory:

        data.append([

            row[0],

            row[1],

            str(row[2]),

            row[3],

            row[4]

        ])

    table = Table(data)

    table.setStyle(TableStyle([

        ("BACKGROUND",(0,0),(-1,0),colors.darkgreen),

        ("TEXTCOLOR",(0,0),(-1,0),colors.white),

        ("GRID",(0,0),(-1,-1),1,colors.black),

        ("BACKGROUND",(0,1),(-1,-1),colors.whitesmoke),

        ("ALIGN",(0,0),(-1,-1),"CENTER"),

        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),

        ("BOTTOMPADDING",(0,0),(-1,0),10)

    ]))

    elements.append(table)

    elements.append(Spacer(1,30))

    # ================= FOOTER =================

    elements.append(

        Paragraph(

            "<b>Generated by Smart Farmer Assistant</b>",

            normal

        )

    )

    elements.append(

        Paragraph(

            "AI Powered Farming Management System © 2026",

            normal

        )

    )

    doc.build(elements)

    buffer.seek(0)

    return send_file(

        buffer,

        as_attachment=True,

        download_name="Inventory_Report.pdf",

        mimetype="application/pdf"

    )

# ===========================
# Test Database
# ===========================

@app.route("/test_db")
def test_db():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT VERSION()")
        version = cur.fetchone()
        cur.close()
        return f"✅ Database Connected Successfully!<br>MySQL Version: {version[0]}"
    except Exception as e:
        return f"❌ Database Connection Failed!<br>{e}"


if __name__ == "__main__":
    app.run(debug=True)