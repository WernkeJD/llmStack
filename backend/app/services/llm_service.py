from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from app.core.config import settings

class LLMService:
    def __init__(self):
        # Initialize the ChatOpenAI model
        # We assume OPENAI_API_KEY is set in the environment
        self.chat_model = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model="gpt-3.5-turbo", # Default model, can be made configurable
            temperature=0.7
        )

    async def generate_response(self, user_input: str, system_prompt: str = "You are a helpful assistant.") -> str:
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_input),
        ]
        
        response = await self.chat_model.ainvoke(messages)
        return response.content

llm_service = LLMService()
