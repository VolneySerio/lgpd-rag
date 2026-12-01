import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException

load_dotenv()

logger = get_logger(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    try:
        logger.info("Starting to build pipeline...")

        vector_builder = VectorStoreBuilder(
            pdf_path=os.path.join(BASE_DIR, "data", "lgpd.pdf"),
            persist_dir=os.path.join(BASE_DIR, "chroma_db")
        )

        vector_builder.build_and_save_vectorstore()

        logger.info("Vector store built successfully...")
        logger.info("Pipeline built successfully...")

    except Exception as e:
        logger.error(f"Failed to execute pipeline {str(e)}")
        raise CustomException("Error during pipeline", e)


if __name__ == "__main__":
    main()