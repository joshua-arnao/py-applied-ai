import json

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "obtiene el clima actual de una ciudad. Usar cuando el usuario pregunta por el clima",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "El nombre de la ciudad, ej: 'Madrid' o 'México City'"
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Unidad de temperatura"
                    }
                },
                "required": ["city"]
            }
        }
    }
]


def get_weather(city: str, unit: str = "celsius") -> dict:
    """Obtener clima"""
    simulated_data = {
        "madrid": {"temperature": 18, "wind_speed": 10.2},
        "mexico city": {"temperature": 22, "wind_speed": 1.0},
        "london": {"temperature": 12, "wind_speed": 2.0},
    }

    city_lower = city.lower()
    wheater_data = simulated_data.get(
        city_lower,
        {
            "temperature": 20,
            "wind_speed": 1.0
        }
    )

    temp = wheater_data["temperature"]
    if unit == "fahrenheit":
        temp = (temp * 9/5) + 32

    return {
        "city": city,
        "temperature": f"{temp}°{'C' if unit == 'celsius' else 'F'}",
        "wind_speed": f"{wheater_data.get('wind_speed', 0)} Km/h"
    }


def execute_tool(name: str, arguments: dict) -> str:
    """Mapea el nombre de la función real"""
    available_functions = {
        "get_weather": get_weather
    }

    if name not in available_functions:
        return json.dumps("error:" f"Función '{name}' no encontrada")

    result = available_functions[name](**arguments)

    return json.dumps(result, ensure_ascii=False)


client = OpenAI()


def run_chat_with_tools(user_message: str) -> str:
    messages = [
        {
            "role": "system",
            "content": "Eres un asistente con acceso a herramientas."
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    response = client.chat.completions.create(
        model="gpt-6-luna",
        messages=messages,
        response_format={"type": "text"},
        tools=TOOLS,
        tool_choice="auto",
        reasoning_effort="none"
    )

    print(f"\nUsuario: {user_message}")

    if response.choices[0].message.tool_calls:
        print(f"\n--- IA decide usar herramientas ------------")
        messages.append(response.choices[0].message)

        for tool_call in response.choices[0].message.tool_calls:
            function_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            print(f" -> {function_name}({arguments})")

            result = execute_tool(function_name, arguments)

            print(f"RESULTADO: {result}")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })

        final_response = client.chat.completions.create(
            model="gpt-6-luna",
            messages=messages,
            response_format={"type": "text"},
            reasoning_effort="none"
        ).choices[0].message

    else:
        final_response = response.choices[0].message

    print(f"\nIA: {final_response.content}")

    return final_response.content
