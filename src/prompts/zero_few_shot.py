from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

client = OpenAI()


def run_zer_few_shot():
    response = client.chat.completions.create(
        model="gpt-6-luna",
        messages=[
            {
                "role": "user",
                "content": "Clasifica este email como URGENTE O NORMAL: "
                "'El servidor de producción está caído, los clientes no puden acceder'" 
            }
        ])

    response_few_shot = client.chat.completions.create(
        model="gpt-6-luna",
        messages=[
            {
                "role": "system",
                "content": "Clasifica emails, Responde solo con un URGENTE o NORMAL. Simplemente responde la clasificacicón, sin explicación"
            },
            {
                "role": "user",
                "content": "Tengo una reunión mañana a las 3pm"
            },
            {
                "role": "assistant",
                "content": "NORMAL"
            },
            {
                "role": "user",
                "content": "La base de datos se corrompió en producción"
            },
            {
                "role": "assistant",
                "content": "URGENTE"
            },
            {
                "role": "user",
                "content": "Puedes revisar mi PR"
            },
            {
                "role": "assistant",
                "content": "NORMAL"
            },
            {
                "role": "user",
                "content": "El servidor de producción está caído, los clientes no puden acceder"
            }
        ]
    )

    print(f"Rpta Zero Shot: {response.choices[0].message.content}")

    print(f"Rpta Few Shot: {response_few_shot.choices[0].message.content}")

