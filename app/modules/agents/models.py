from agents.extensions.models.litellm_model import LitellmModel
from app.core import setting
from app.core.setting import setting
from dotenv import load_dotenv

llm_model = LitellmModel(
    base_url="https://openrouter.ai/api/v1",
    model="openrouter/qwen/qwen3.5-35b-a3b",
    api_key=setting.OPENAI_API_KEY,
)