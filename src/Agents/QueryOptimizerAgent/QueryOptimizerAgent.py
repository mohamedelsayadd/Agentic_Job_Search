from src.services.LLMService import LLMFactory
from src.Agents.QueryOptimizerAgent.prompts import Prompts
from src.Agents.state import AgentState
from langchain_core.prompts import ChatPromptTemplate
from typing import Dict
from dotenv import load_dotenv
import os

load_dotenv()

class QueryOptimizerAgent:
    def __init__(self):
        self.system_prompt = Prompts.QUERY_OPTIMIZATION_PROMPT.value
        self.llm = LLMFactory.create_llm_service(provider=os.getenv("MODEL_PROVIDER"))
        
    def optimize(self,state:AgentState) -> Dict: 
        
        user_query = state.get("user_query","AI Engineer role")
        
        messages = ChatPromptTemplate.from_messages([
            ("system",self.system_prompt),
            ("human",user_query)
        ])
        
        formatted_messages = messages.format_messages()
        
        response = self.llm.chat(messages=formatted_messages)
        
        optimized_query = response.content.strip()
        return {
            "optimized_query":optimized_query,
            "current_step":"optimize"
        }