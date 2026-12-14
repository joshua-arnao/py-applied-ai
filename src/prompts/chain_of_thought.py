from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

client = OpenAI()

def run_chain_of_thougth():
    problem = """
    Una empres tiene 3 servicodres. Cada servidor manera 1_200 request/hora
    Tiene picos de 4_500 request/hora los lunes.
    ¿Cuántos servidores adicionales necesitan para los picos?
    """
    response_without_cot = client.chat.completions.create(
        model="gpt-6-luna",
        messages=[{
            "role": "user",
            "content": f"Responde solo el número: {problem}"
        }]
    )

    response_with_cot = client.chat.completions.create(
        model="gpt-6-luna",
        messages=[
            {
                "role": "user",
                "content": f"""
                {problem}

                Piensa paso a paso:
                1. Cálcula la capacidad actual.
                2. Cálcula el deficit en pico
                3. Determina cuátons servidores adicionalesse necesitan
                4. Da la respuesta final
                 """
            }
        ]
    )

    print(f"Rpta Without CoT: {response_without_cot.choices[0].message.content}")
    print(f"Rpta With CoT: {response_with_cot.choices[0].message.content}")
