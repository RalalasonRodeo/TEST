from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd

app = Flask(__name__)

# Charger le modèle
model = joblib.load('car_price_model.joblib')

# Tes listes extraites de Colab
makes = ['Volkswagen', 'Chevrolet', 'Ford', 'Honda', 'Toyota', 'Mercedes-Benz', 'FIAT', 'Cadillac', 'Hyundai', 'Chrysler']
models = ['Jetta', 'Volt', 'Focus', 'Odyssey', 'Cruze', '4Runner', 'Mercedes-AMG C-Class', '500', 'Explorer', 'CTS']
years = [2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023]
trims = ['2.0L S', 'base', 'SE', 'EX-L', '1LT', 'TRD Sport', 'C 63 S AMG', 'Pop', 'XLT', '2.0 Luxury']

@app.route('/')
def index():
    return render_template('index.html', makes=makes, models=models, years=years, trims=trims)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        year = int(request.form['year'])
        make = request.form['make']
        model_car = request.form['model']
        miles = float(request.form['miles'])
        trim = request.form['trim']

        input_data = pd.DataFrame([{
            'year': year,
            'make': make,
            'model': model_car,
            'miles': miles,
            'trim': trim
        }])

        prediction = model.predict(input_data)[0]
        return render_template('index.html', makes=makes, models=models, years=years, trims=trims, prediction_text=f"Prix estimé : {prediction:.2f} $")

    except Exception as e:
        return render_template('index.html', makes=makes, models=models, years=years, trims=trims, prediction_text=f"Erreur : {str(e)}")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
