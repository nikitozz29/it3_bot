import openai
from it3_bot import config
from pathlib import Path

from .enums import ResourcePath
from .Reader import Reader


class DeepSeekMessage:
    def __init__(self, prompt_name: str):
        self._path = ResourcePath.RESOURCE_DIR.value / ResourcePath.PROMPTS_DIR.value / Path(prompt_name + '.txt')
        self.message_list = []

    async def init_message(self):
        prompt = await self._load_prompt()
        self.message_list.append({
            'role': 'system',
            'content': prompt,
        }
        )

    async def _load_prompt(self):
        reader = Reader(self._path)
        return await reader.load()

class DeepSeek:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        self._token = config.DEEP_SEEK_TOKEN
        self._client = openai.AsyncOpenAI(
            api_key=self._token,
            base_url='https://api.deepseek.com/'
        )

    async def request(self, message: DeepSeekMessage):
        response = await self._client.chat.completions.create(
            model='deepseek_chat',
            messages=message.message_list
        )
        return response.choices[0].message.content