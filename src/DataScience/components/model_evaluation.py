import mlflow
from sklearn.metrics import mean_absolute_error,r2_score,mean_squared_error
from src.DataScience.entity.config_entity import ModelEvalutionConfig
from urllib.parse import urlparse
from src.DataScience.utils.common import save_json
from pathlib import Path
import mlflow.sklearn
import numpy as np
import joblib
import os
import pandas as pd

class ModelEvaluation():
    def __init__(self,config: ModelEvalutionConfig):
        self.config = config

    def model_evaluation(self,actual,pred):
        rmse = np.sqrt(mean_squared_error(actual,pred))
        r2 = r2_score(actual,pred)
        mae = mean_absolute_error(actual,pred)

        return rmse,r2,mae

    def log_into_mlflow(self):

        test_data = pd.read_csv(self.config.test_data_path)
        model = joblib.load(self.config.model_path)

        x_test = test_data.drop([self.config.target_column],axis=1)
        y_test = test_data[[self.config.target_column]]

        mlflow.set_experiment("Model Tracking")

        with mlflow.start_run():

            predicted_qualities = model.predict(x_test)

            (rmse,r2,mae) = self.model_evaluation(y_test,predicted_qualities)

            scores = ({"rmse" : {rmse}, "mae" : {mae}, "r2_score" : {r2}})

            save_json(path=Path(self.config.metric_file_name),data=scores)

            mlflow.log_params(self.config.all_params)

            mlflow.log_metric("rmse",rmse)
            mlflow.log_metric("r2",r2)
            mlflow.log_metric("mae",mae)

            mlflow.sklearn.log_model(model,"model",registered_model_name="Elasticnet Model")