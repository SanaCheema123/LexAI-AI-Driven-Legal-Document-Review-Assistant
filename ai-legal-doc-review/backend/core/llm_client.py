"""
backend/core/llm_client.py
Unified LLM client — supports OpenRouter, Gemini, OpenAI
"""
import logging
import os
import requests
from dotenv import load_dotenv

# Force reload .env from the project root
import pathlib
env_path = pathlib.Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

logger = logging.getLogger(__name__)


class LLMClient:
    def __init__(self):
        self.provider = os.getenv("LLM_PROVIDER", "openrouter").lower()
        self.openrouter_api_key = os.getenv("OPENROUTER_API_KEY", "")
        self.openrouter_model = os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3.1-8b-instruct:free")
        self._client = None
        self._init_client()

    def _init_client(self):
        if self.provider == "openrouter":
            if not self.openrouter_api_key:
                raise ValueError("OPENROUTER_API_KEY is not set in .env")
            logger.info(f"OpenRouter client ready — model: {self.openrouter_model}")

        elif self.provider == "openai":
            from openai import OpenAI
            self._client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", ""))
            logger.info("OpenAI client initialised")

        elif self.provider == "gemini":
            import google.generativeai as genai
            genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))
            self._client = genai.GenerativeModel("gemini-1.5-flash")
            logger.info("Gemini client initialised")

        else:
            raise ValueError(f"Unknown LLM provider: {self.provider}")

    def generate(self, prompt: str, temperature: float = 0.3, max_tokens: int = 4096) -> str:
        if self.provider == "openrouter":
            return self._call_openrouter(prompt, temperature, max_tokens)

        elif self.provider == "openai":
            response = self._client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content

        elif self.provider == "gemini":
            response = self._client.generate_content(
                prompt,
                generation_config={
                    "temperature": temperature,
                    "max_output_tokens": max_tokens,
                },
            )
            return response.text

    def _call_openrouter(self, prompt: str, temperature: float, max_tokens: int) -> str:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {self.openrouter_api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost:5000",
                "X-Title": "AI Legal Document Review",
            },
            json={
                "model": self.openrouter_model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": temperature,
                "max_tokens": max_tokens,
            },
            timeout=120,
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    def is_available(self) -> bool:
        try:
            result = self.generate("Say OK only.", temperature=0, max_tokens=5)
            return bool(result)
        except Exception:
            return False


llm_client = LLMClient()