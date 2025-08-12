from flask import Flask, request, jsonify, render_template
import json
import joblib
import pandas as pd

app = Flask(__name__)

# Charger les données hiérarchiques
with open('car_data.json') as f:
    car_data = json.load(f)

# Charger le modèle
model = joblib.load('car_price_model.joblib')

@app.route('/')
def index():
    makes = list(car_data.keys())
    return render_template('index.html', makes=makes)

@app.route('/get_models/<make>')
def get_models(make):
    models = list(car_data.get(make, {}).keys())
    return jsonify(models)

@app.route('/get_years/<make>/<model>')
def get_years(make, model):
    years = car_data.get(make, {}).get(model, {}).get("years", [])
    return jsonify(years)

@app.route('/get_trims/<make>/<model>')
def get_trims(make, model):
    trims = car_data.get(make, {}).get(model, {}).get("trims", [])
    return jsonify(trims)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        input_data = pd.DataFrame([{
            'year': data['year'],
            'make': data['make'],
            'model': data['model'],
            'miles': data['miles'],
            'trim': data['trim']
        }])
        prediction = model.predict(input_data)[0]
        return jsonify({'prediction': f"{prediction:.2f}"})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)