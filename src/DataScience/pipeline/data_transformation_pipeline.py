from src.DataScience.config.configuration import ConfigurationManager
from src.DataScience.components.data_transformation import DataTransformation
from src.DataScience import logger

STAGE_NAME = "Data Transformation Stage"

class DataTransformationPipeline:
    def __init__(self):
        pass

    def data_transformation(self):
            try:
                config = ConfigurationManager()

                data_transformation_config = config.get_transformation_config()

                data_transformation = DataTransformation(
                    config=data_transformation_config
                )

                data_transformation.traintestsplitting()

            except Exception as e:
                raise e

if __name__ == '__main__':

    try:
        logger.info(
            f">>>>>>> stage {STAGE_NAME} started <<<<<<"
        )

        obj = DataTransformationPipeline()
        obj.data_transformation()

        logger.info(
            f">>>>>>> stage {STAGE_NAME} completed <<<<<<\n\nx===============x"
        )

    except Exception as e:
        logger.exception(e)
        raise e