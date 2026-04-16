import sys
from pathlib import Path

# Add the root directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data_loader import Anime_DataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("starting to build pipeline...")
        data_loader = Anime_DataLoader(original_csv="data/anime_with_synopsis.csv", processed_csv="data/anime_updated.csv")
        processed_csv = data_loader.load_and_proces()
        logger.info(f"Data loaded and processed successfully, saved to {processed_csv}" )

        vector_builder = VectorStoreBuilder(csv_path=processed_csv, persist_directory="chroma_db")
        vector_store = vector_builder.build_vector_store()
        logger.info("Vector store built successfully")

        logger.info("Pipeline built successfully")

    except Exception as e:
        logger.error(f"Error building pipeline: {str(e)}")
        raise CustomException("Failed to build pipeline", e)


if __name__ == "__main__":
    main()
