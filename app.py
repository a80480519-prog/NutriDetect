from flask import Flask, render_template, request, jsonify
import pickle
import os

app = Flask(__name__)

# ================= AI MODEL =================
AI_AVAILABLE = os.path.exists("ai_model/model.pkl")

if AI_AVAILABLE:
    model = pickle.load(open("ai_model/model.pkl", "rb"))
    vectorizer = pickle.load(open("ai_model/vector.pkl", "rb"))

# ================= VITAMIN DATABASE =================
VITAMIN_INFO = {
    "Vitamin A": {
        "keywords": ["night blindness", "vision", "eyes", "dry eyes"],
        "foods": ["Carrots", "Spinach", "Milk"],
        "tips": "Eat orange and green vegetables regularly.",
        "image": "vitaminA.png"
    },
    "Vitamin B12": {
        "keywords": ["tired", "fatigue", "numb", "tingling", "weakness"],
        "foods": ["Eggs", "Fish", "Milk"],
        "tips": "Include animal-based foods or supplements.",
        "image": "vitaminB12.png"
    },
    "Vitamin C": {
        "keywords": ["cold", "bleeding gums", "immunity", "mouth sores"],
        "foods": ["Oranges", "Guava", "Lemon"],
        "tips": "Eat citrus fruits daily.",
        "image": "vitaminC.png"
    },
    "Vitamin D": {
        "keywords": ["bone pain", "back pain", "joint pain", "muscle pain"],
        "foods": ["Sunlight", "Milk", "Fish"],
        "tips": "Get 15–20 minutes of sunlight daily.",
        "image": "vitaminD.png"
    },
    "Vitamin E": {
        "keywords": ["hair fall", "dry skin", "aging skin"],
        "foods": ["Almonds", "Seeds", "Spinach"],
        "tips": "Good for skin and hair health.",
        "image": "vitaminE.png"
    }
}

# ================= ROUTES =================
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    user_text = request.json["condition"].lower()

    # 🔐 RULE BASED MATCHING (PRIMARY)
    for vitamin, info in VITAMIN_INFO.items():
        for word in info["keywords"]:
            if word in user_text:
                return jsonify({
                    "vitamin": vitamin,
                    "foods": info["foods"],
                    "tips": info["tips"],
                    "image": info["image"]
                })

    # 🤖 AI BACKUP (SECONDARY)
    if AI_AVAILABLE:
        X = vectorizer.transform([user_text])
        pred = model.predict(X)[0]

        if pred in VITAMIN_INFO:
            info = VITAMIN_INFO[pred]
            return jsonify({
                "vitamin": pred,
                "foods": info["foods"],
                "tips": info["tips"],
                "image": info["image"]
            })

    return jsonify({
        "error": "Symptoms unclear. Please describe more clearly."
    })

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
