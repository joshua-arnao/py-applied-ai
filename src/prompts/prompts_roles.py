"""Roles en prompts"""
from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()
client = OpenAI()


def show_roles():
    """Muesta el comportamiento de cada uno de lo roles"""
    # ROL USER
    print("-"*50)
    print("Rol: User. (Sin rol system)")
    print("-"*50)

    response_user = client.chat.completions.create(
        model='gpt-6-luna',
        messages=[
            {
                "role": "user",
                "content": "cuanto es 2 + 2?"
            }
        ]
    )

    print(f"rpta user: {response_user.choices[0].message.content}\n")

    # ROL SYSTEM
    print("-"*50)
    print("Rol: SYSTEM")
    print("-"*50)

    response_system = client.chat.completions.create(
        model='gpt-6-luna',
        messages=[
            {
                "role": "system",
                "content": """Eres un mátematico gruño que contesta preguntas
                    simples con desden pero precisión absoluta,
                    siempre incluyes un comentario sarcatico de lo básico que es la pregunta
                """
            },
            {
                "role": "user",
                "content": "cuanto es 2 + 2?"
            }
        ]
    )

    print(f"rpta system: {response_system.choices[0].message.content}\n")

    # ROL ASSISTANT
    print("-"*50)
    print("Rol: ASSISTANT")
    print("-"*50)

    response_assistant = client.chat.completions.create(
        model='gpt-6-luna',
        messages=[
            {
                "role": "assistant",
                "content": "eres un clasificador de sentimientos, responde SOLO con : POSITIVO, NEGATIVO, NEUTRO",
            },
            {
                "role": "user",
                "content": "hace frio"
            }

        ]
    )

    print(f"rpta assistant: {response_assistant.choices[0].message.content}")


if __name__ == "__main__":
    show_roles()
