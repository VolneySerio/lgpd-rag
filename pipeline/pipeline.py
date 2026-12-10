import os

from src.vector_store import VectorStoreBuilder
from src.recommender import LGPDRecommender
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException
from src.guardrails.guardrail_pipeline import GuardrailPipeline
from src.guardrails.input.content_filter import ContentFilter

logger = get_logger(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

guardrails = GuardrailPipeline(
    input_guards=[
        ContentFilter()
    ],
    context_guards=[],
    output_guards=[]
)

class LGPDRecommenderPipeline:
    def __init__(self, persist_dir=os.path.join(BASE_DIR, "chroma_db")):
        try:
            logger.info("Initializing Recommendation Pipeline")

            vector_builder = VectorStoreBuilder(
                pdf_path="",
                persist_dir=persist_dir
            )

            retriever = vector_builder.load_vector_store().as_retriever()

            self.recommender = LGPDRecommender(
                retriever=retriever,
                api_key=GROQ_API_KEY,
                model_name=MODEL_NAME
            )

            logger.info("Pipeline initialized successfully!")

        except Exception as e:
            logger.error(f"Failed to initialize pipeline {str(e)}")
            raise CustomException("Error during pipeline initialization", e)

    def recommend(self, query: str) -> str:
        try:
            #Pensar no middleware para call limit
            logger.info("Received a query")

            recommendation = self.recommender.get_recommendation(query)

            logger.info("Recommendation generated successfully...")
            return recommendation

        except Exception as e:
            logger.error(f"Failed to get recommendation {str(e)}")
            raise CustomException("Error during getting recommendation", e)