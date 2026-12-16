import json
from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
Eres un extractor de información de noticias. Si la noticia está en otro idioma traduce al Español.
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

news = """
Apple anunció hoy que Tim Cook presentará el nuevo iPhone 17 Pro
el próximo 15 de septiembre de 2025 en Cupertino, California.
El dispositivo costará desde $1,199 USD y contará con chip A19.
"""


def run_news_extractor():
    """News extractor excec"""
    print("Extractor de noticias")
    print("-"*40)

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

    # print(f"Rpta noticias: {json_data}")

    for key, value in json_data.items():
        print(f"{key}: {value}")