from flask import Flask, render_template, request, jsonify
from model.anxiety_model import detect_anxiety, generate_advice

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json
    text = data["text"]

    anxiety_level = detect_anxiety(text)
    advice = generate_advice(anxiety_level)

    return jsonify({
        "anxiety_level": anxiety_level,
        "advice": advice
    })


if __name__ == "__main__":
    app.run(debug=True)