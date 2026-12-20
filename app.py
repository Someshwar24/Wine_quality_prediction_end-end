import subprocess
import sys
from flask import Flask,render_template,jsonify,request
import os
import numpy as np
import pandas as pd
from src.DataScience.pipeline.prediction_pipeline import PredictionPipeline

app = Flask(__name__)

@app.route("/",methods=['GET'])
def homepage():
    return render_template("index.html")

@app.route("/train",methods=['GET'])
def training():
    subprocess.run([sys.executable, "main.py"], check=True)
    return "Training Successful"

@app.route('/predict', methods=['POST', 'GET'])
def index():

    if request.method == "POST":

        try:
            fixed_acidity = float(request.form.get('fixed_acidity'))
            volatile_acidity = float(request.form.get('volatile_acidity'))
            citric_acid = float(request.form.get('citric_acid'))
            residual_sugar = float(request.form.get('residual_sugar'))
            chlorides = float(request.form.get('chlorides'))
            free_sulfur_dioxide = float(request.form.get('free_sulfur_dioxide'))
            total_sulfur_dioxide = float(request.form.get('total_sulfur_dioxide'))
            density = float(request.form.get('density'))
            pH = float(request.form.get('pH'))
            sulphates = float(request.form.get('sulphates'))
            alcohol = float(request.form.get('alcohol'))

            data = np.array([
                fixed_acidity,
                volatile_acidity,
                citric_acid,
                residual_sugar,
                chlorides,
                free_sulfur_dioxide,
                total_sulfur_dioxide,
                density,
                pH,
                sulphates,
                alcohol
            ]).reshape(1,-1)

            prediction = PredictionPipeline().predict(data)

            return render_template(
                'result.html',
                prediction=prediction
            )

        except Exception as e:
            return f"Error during prediction: {str(e)}"

    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True,host="0.0.0.0",port=5001)