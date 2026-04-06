from flask import Flask, render_template, request, jsonify
import joblib
from utils.preprocess import preprocess_text
import json

app = Flask(__name__)

# Load model & TF-IDF
model = joblib.load("sentiment_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

# If label encoder exists
try:
    le = joblib.load("model/label_encoder.pkl")
    USE_LABEL_ENCODER = True
except:
    USE_LABEL_ENCODER = False


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    text = data["text"]

    cleaned = preprocess_text(text)
    vec = tfidf.transform([cleaned])

    # Prediksi label
    label = model.predict(vec)[0]

    # Ambil score dari decision_function
    scores = model.decision_function(vec)[0]
    class_index = list(model.classes_).index(label)
    score = float(scores[class_index])

    return jsonify({
        "label": label,
        "score": score
    })

@app.route("/metrics")
def metrics():
    with open("metrics.json", "r") as f:
        data = json.load(f)
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
