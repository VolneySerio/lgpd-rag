from langchain_classic.chains import RetrievalQA
from langchain_groq import ChatGroq
from src.prompt_template import get_lgpd_prompt
from src.guardrails.guardrail_pipeline import GuardrailPipeline
from src.guardrails.base import GuardrailBlocked

class LGPDRecommender:
    def __init__(self, retriever ,api_key: str, model_name: str, guardrails: GuardrailPipeline):
        self.guardrails = guardrails
        self.llm = ChatGroq(
            api_key=api_key,
            model=model_name,
            temperature=0
            #mudar rede neural
        )

        self.prompt = get_lgpd_prompt()

        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=True,
            chain_type_kwargs={"prompt": self.prompt}
        )

    def get_recommendation(self, query: str):

        try:
            # passando o input pra validar o tamanho do prompt
            query = self.guardrails.validate_input(query)
            
            result = self.qa_chain.invoke({"query": query})

            return result["result"]
        
        except GuardrailBlocked:

            return "Não foi possível processar a solicitação"