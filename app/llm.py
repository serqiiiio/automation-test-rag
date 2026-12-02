from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from app.config import get_settings


def get_llm():
    load_dotenv()
    settings = get_settings()
    return init_chat_model(
        model=settings.llm_model,
        model_provider=settings.llm_provider,
    )
