"""Librerias de OpenAI"""
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
response = client.chat.completions.create(model='gpt-4o-mini', messages=[
    {
        "role": "user",
        "content": "Di Hola en 3 idiomas, Español, Ingles e Italiano"
    }
])

text = response.choices[0].message.content

print("\n---RESPUESTA----------")
print(text)
print(f"LOG: Id-{response.id} | Model: {response.model}")

print("\n---USO DE TOKENS------")
print(f"Tokens de entrada: {response.usage.prompt_tokens}")
print(f"Tokens de salida: {response.usage.completion_tokens}")
print("----------------------")
print(f"Total Tokens: {response.usage.total_tokens}")

cost_input = (response.usage.prompt_tokens / 1_000_000) * 0.15
cost_output = (response.usage.completion_tokens / 1_000_000) * 0.60
total_cost = cost_input + cost_output

print(f"\nCosto estimado: ${total_cost:.6f}")
