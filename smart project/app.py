from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import joblib

app = Flask(__name__)
model = joblib.load('floods.save')
scaler = joblib.load('transform.save')

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/intro')
def intro():
    return render_template('intro.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        # Features from flood dataset: Temp, Humidity, Cloud Cover, ANNUAL, Jan-Feb, Mar-May, Jun-Sep, Oct-Dec, avgjune, sub
        features = [float(request.form[f]) for f in ['Temp', 'Humidity', 'CloudCover', 'ANNUAL', 'JanFeb', 'MarMay', 'JunSep', 'OctDec', 'avgjune', 'sub']]
        features_scaled = scaler.transform([features])
        prediction = model.predict(features_scaled)[0]
        if prediction == 1:
            return render_template('chance.html')
        else:
            return render_template('no_chance.html')
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
