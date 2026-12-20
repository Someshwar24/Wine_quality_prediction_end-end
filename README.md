# Wine Quality Prediction – End-to-End Machine Learning Project

## Project Overview
An end-to-end Machine Learning project that predicts wine quality based on its physicochemical properties using the UCI Wine Quality dataset. The project covers data ingestion, validation, transformation, model training, evaluation, and deployment through a Flask web application.

## Objectives
- Build a complete, modular machine learning pipeline.
- Perform data validation and preprocessing.
- Train and evaluate a regression model.
- Track model experiments using MLflow.
- Develop a Flask interface for real-time wine quality predictions.

## Dataset
**Source:** [UCI Wine Quality Dataset](https://archive.ics.uci.edu/dataset/186/wine+quality)

The model uses 11 input features:

- Fixed acidity
- Volatile acidity
- Citric acid
- Residual sugar
- Chlorides
- Free sulfur dioxide
- Total sulfur dioxide
- Density
- pH
- Sulphates
- Alcohol

**Target variable:** Wine quality score.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- MLflow
- Joblib
- Flask
- PyYAML
- Git and GitHub

## Project Workflow
1. **Data Ingestion:** Downloads and extracts the wine quality dataset.
2. **Data Validation:** Checks the dataset structure and expected columns.
3. **Data Transformation:** Prepares the data and splits it into training and testing datasets.
4. **Model Training:** Trains an ElasticNet regression model.
5. **Model Evaluation:** Evaluates model performance and records metrics.
6. **Prediction Application:** Uses Flask to collect user inputs and generate wine quality predictions.

## Project Structure
```text
DataScienceProject/
├── artifacts/
├── config/
├── logs/
├── mlruns/
├── research/
├── src/
│   └── DataScience/
│       ├── components/
│       ├── config/
│       ├── constants/
│       ├── entity/
│       ├── pipeline/
│       └── utils/
├── templates/
│   ├── index.html
│   └── result.html
├── app.py
├── main.py
├── params.yaml
├── schema.yaml
├── requirements.txt
└── README.md
```

## Installation and Execution

### 1. Clone the repository
```bash
git clone https://github.com/Someshwar24/DataScienceProject.git
cd DataScienceProject
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the ML pipeline
```bash
python main.py
```

### 5. Launch the Flask application
```bash
python app.py
```

Open the application at:

`http://127.0.0.1:5001/`

Enter the 11 wine properties to generate a predicted quality score.

## Model
**Algorithm:** ElasticNet Regression

The trained model is serialized using Joblib and loaded by the prediction pipeline for inference.

## Experiment Tracking
MLflow is used to track model evaluation and experiments.

---

**Author:** Someshwar  
**Repository:** [DataScienceProject](https://github.com/Someshwar24/DataScienceProject)