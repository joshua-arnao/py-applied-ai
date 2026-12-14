from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

client = OpenAI()

def call_ai(messages: list, temperature: float = 0.1) -> str:
    """Función que crea y ejecutar el cliente"""
    response = client.chat.completions.create(
        model="gpt-6-luna",
        messages=messages,
        temperature=temperature
    )

    return response.choices[0].message.content