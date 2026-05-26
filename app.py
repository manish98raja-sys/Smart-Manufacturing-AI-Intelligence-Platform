from flask import Flask, request, jsonify
import joblib
import pandas as pd

# Load trained model
model = joblib.load('../deployment/xgb_model.pkl')

# Create Flask app
app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return "Smart Manufacturing AI API Running"

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():

    data = request.json

    input_data = pd.DataFrame([data])

    prediction = model.predict(input_data)

    result = "High" if prediction[0] == 0 else "Low"

    return jsonify({
        'Prediction': result
    })

# Run app
if __name__ == '__main__':
    app.run(debug=True)