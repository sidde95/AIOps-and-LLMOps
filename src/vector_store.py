from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings

from dotenv import load_dotenv
from utils.logger import logging_config
from utils.custom_exception import CustomException

load_dotenv()
logger = logging_config()

class VectorStoreBuilder:
    """Builds a vector store from a CSV file using Chroma and HuggingFace embeddings."""
    
    def __init__(self, csv_path: str, persist_directory: str = "chroma_db"):
        """Initialize the VectorStoreBuilder.
        
        Args:
            csv_path: Path to the CSV file to load
            persist_directory: Directory where the vector store will be persisted
        """
        self.csv_path = csv_path
        self.persist_directory = persist_directory
        try:
            self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
            logger.info(f"Embeddings model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load embeddings model: {str(e)}")
            raise CustomException("Failed to initialize embeddings", e)

    def build_vector_store(self):
        """Build and persist a vector store from CSV data.
        
        Returns:
            Chroma: The built vector store object
            
        Raises:
            CustomException: If any step in the process fails
        """
        try:
            logger.info(f"Loading CSV from {self.csv_path}")
            loader = CSVLoader(
                file_path=self.csv_path,
                encoding="utf-8",
                metadata_columns=[]
            )
            data = loader.load()
            logger.info(f"Loaded {len(data)} documents from CSV")
            
            logger.info("Splitting documents into chunks")
            splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
            texts = splitter.split_documents(data)
            logger.info(f"Created {len(texts)} text chunks")
            
            logger.info(f"Building vector store with embeddings")
            vector_store = Chroma.from_documents(
                texts,
                self.embeddings,
                persist_directory=self.persist_directory
            )
            logger.info(f"Vector store built and persisted to {self.persist_directory}")
            
            return vector_store
            
        except Exception as e:
            logger.error(f"Failed to build vector store: {str(e)}")
            raise CustomException("Failed to build vector store", e)

    def load_vector_store(self):
        """Load an existing persisted vector store.
        
        Returns:
            Chroma: The loaded vector store object
        """
        try:
            logger.info(f"Loading vector store from {self.persist_directory}")
            vector_store = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )
            logger.info("Vector store loaded successfully")
            return vector_store
        except Exception as e:
            logger.error(f"Failed to load vector store: {str(e)}")
            raise CustomException("Failed to load vector store", e)