"""
JSON mode
"""

import json
from dotenv import load_dotenv

from openai import OpenAI

agent = OpenAI()


def run_json_mode():
    print("Respuesta en Texto Libre")
    print("-"*40)

    # response = agent.chat.completions.create(
    #     model="gpt-6-luna",
    #     messages=[
    #         {
    #             "role": "user",
    #             "content": "Dame información sobre python: año de creación, creador y usos principales"
    #         }
    #     ]
    # )

    # print(f"Rpta: {response.choices[0].message.content}")

    print("\nRespuesta en JSON Mode")
    print("-"*40)

    response_json = agent.chat.completions.create(
        model="gpt-6-luna",
        messages=[
            {
                "role": "system",
                "content": "Responde siempre en formato JSON valido con las variables siempre en ingles y si tienen espacios usar '_'"
            },
            # {
            #     "role": "user",
            #     "content": """Dame información sobre python en este format exacto:
            #     {
            #         "language": "nombre",
            #         "creation_year": numero,
            #         "creator": "nombre",
            #         "principal_users": ["uso1", "uso2", "uso3"]

            #     }
            #     """
            # }
            {
                "role": "user",
                "content": "Dame información sobre python: año de creación, creador y usos principales"
            }
        ],
       response_format={"type": "json_object"}
    )

    json_data = json.loads(response_json.choices[0].message.content)

    print(f"Rpta JSON: {json_data}")
    print(f"JSON - Año de creación: {json_data["creation_year"]}")