"""
News extrator with API
"""
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from src.services.news_service import NewsService

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

client =  OpenAI()


SYSTEM_PROMPT = """Eres un extractor de información de noticias. Si la noticia está en otro idioma traduce al Español.
                Extrae entidades y devuelve SOLO JSON válido con esta estructura:
                {
                    "empresa": string,
                    "persona": string,
                    "producto": string,
                    "noticia_destacada": string,
                    "palabras_clave": string,
                    "fecha": string (formato ISO: YYYY-MM-DD),
                    "lugar": string,
                    "precio_usd": number or null
                }
"""


def run_news_extractor_api():
    """News extracto whith API exce"""
    news_service = NewsService(NEWS_API_KEY)
    news = news_service.get_latest_tech_news()

    response = client.chat.completions.create(
        model="gpt-6-luna",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": news
            }
        ],
        response_format={"type": "json_object"}
    )

    json_data = json.loads(response.choices[0].message.content)

    print(json_data)