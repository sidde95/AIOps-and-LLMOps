import os
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from src.prompt_template import get_amine_prompt
from dotenv import load_dotenv

load_dotenv()

class AnimeRecommender:
    """Anime recommendation system using LangChain and Groq LLM."""
    
    def __init__(self, retriever, api_key: str, model_name: str):
        """Initialize the recommender with LLM and retrieval chain.
        
        Args:
            retriever: Vector store retriever for context
            api_key: Groq API key
            model_name: LLM model name to use
        """
        self.llm = ChatGroq(api_key=api_key, model=model_name, temperature=0)
        self.prompt = get_amine_prompt()
        
        self.qa_chain = (
            {
                "context": retriever,
                "input": RunnablePassthrough()
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )
    
    def get_recommendation(self, query: str):
        """Get anime recommendations based on user query.
        
        Args:
            query: User's question or preference
            
        Returns:
            str: Recommended animes with explanations
        """
        return self.qa_chain.invoke(query)
