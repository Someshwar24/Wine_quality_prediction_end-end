from src.DataScience.config.configuration import ConfigurationManager
from src.DataScience.components.model_training import ModelTraining
from src.DataScience import logger

STAGE_NAME = "Model Training Stage"

class ModelTrainingPipeline:
    def __init__(self):
        pass

    def model_training(self):
            try:
                config = ConfigurationManager()

                model_training_config = config.get_model_trainer_config()

                model_training = ModelTraining(
                    config=model_training_config
                )

                model_training.model_training()

            except Exception as e:
                raise e

if __name__ == '__main__':

    try:
        logger.info(
            f">>>>>>> stage {STAGE_NAME} started <<<<<<"
        )

        obj = ModelTrainingPipeline()
        obj.model_training()

        logger.info(
            f">>>>>>> stage {STAGE_NAME} completed <<<<<<\n\nx===============x"
        )

    except Exception as e:
        logger.exception(e)
        raise e