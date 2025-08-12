from flask import Flask, request, render_template, jsonify
import joblib
import pandas as pd
import json

app = Flask(__name__)

# Charger le modèle
model = joblib.load('car_price_model.joblib')

# Charger la structure hiérarchique depuis relations.json
with open("relations.json", "r", encoding="utf-8") as f:
    car_data = json.load(f)

# Liste des marques (Make)
makes = list(car_data.keys())

@app.route('/')
def index():
    return render_template('index.html', makes=makes, car_data=json.dumps(car_data))

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        year = int(data['year'])
        make = data['make']
        model_car = data['model']
        miles = float(data['miles'])
        trim = data['trim']

        input_data = pd.DataFrame([{
            'year': year,
            'make': make,
            'model': model_car,
            'miles': miles,
            'trim': trim
        }])

        prediction = model.predict(input_data)[0]
        return jsonify({"prediction": round(float(prediction), 2)})

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
