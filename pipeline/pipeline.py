import sys
from pathlib import Path

# Add the root directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self, persist_directory: str = "chroma_db"):
        try:
            logger.info("Initializing Recommendation Pipeline")

            vector_build = VectorStoreBuilder(csv_path = "", persist_directory= persist_directory)
            retriever = vector_build.load_vector_store().as_retriever()
            self.recommender = AnimeRecommender(retriever, GROQ_API_KEY, MODEL_NAME)
            logger.info("Pipeline initialized successfully...")


        except Exception as e:
            logger.error(f"Error initializing pipeline: {str(e)}")
            raise CustomException("Failed to initialize recommendation pipeline", e)
        

    def recommend(self, query: str) -> str:
        try:
            logger.info(f"Received recommendation query: {query}")
            return self.recommender.get_recommendation(query)
        except Exception as e:
            logger.error(f"Error during recommendation: {str(e)}")
            raise CustomException("Failed to get recommendation", e)