import config
from llama_index.llms.openrouter import OpenRouter


def openapi_llm(temperature: float = 0.1, max_tokens: int = 500, max_retries: int = 3):
    llm = OpenRouter(
        model=config.settings.MODEL_NAME,
        api_key=config.settings.MODEL_API_KEY,
        api_base=config.settings.MODEL_BASE_URL,
        temperature=temperature,
        max_retries=max_retries,
        max_tokens=max_tokens,
    )

    return llm
