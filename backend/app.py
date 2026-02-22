from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import os

app = Flask(__name__)
CORS(app)

# Correct model path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "model_pipeline.pkl")

print("Loading model from:", MODEL_PATH)

model = joblib.load(MODEL_PATH)


@app.route("/")
def home():
    return "House Price Prediction API is Running!"


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        print("Received data:", data)

        input_df = pd.DataFrame([data])
        prediction = model.predict(input_df)

        return jsonify({
            "predicted_price": float(prediction[0])
        })

    except Exception as e:
        print("Error:", str(e))
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)