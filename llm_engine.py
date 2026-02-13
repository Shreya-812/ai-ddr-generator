import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


class LLMEngine:

    def __init__(self, model="models/gemini-flash-lite-latest"):


        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate(self, prompt: str) -> str:

        response = self.client.models.generate_content(
            model=self.model,
            contents=[{
                "role": "user",
                "parts": [{"text": prompt}]
            }]
        )

        return response.text.strip()
