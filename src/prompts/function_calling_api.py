import json

from dotenv import load_dotenv
from openai import OpenAI

from src.helpers.ai_client import call_ai_tools
from src.services.weather_service import WheaterService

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
    weather_service = WheaterService()

    weather = weather_service.get_current_weather_by_city(city)

    print(weather)

    temp = weather["temperature"]

    if unit == "fahrenheit":
        temp = (temp * 9/5) + 32

    return {
        "city": city,
        "temperature": f"{temp}°{'C' if unit == 'celsius' else 'F'}",
        "wind_speed": f"{weather.get('windspeed', 0)} Km/h"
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

    message_ia = call_ai_tools(
        messages, 0.1, "text", TOOLS, "auto"
    )

    print(f"\nPreguntal del Usuario: {user_message}")

    print("\n--- 1era Llamada al modelo ---")
    print("-"*20)
    print(f"\n-> Datos enviados al modelo : {messages}")

    if message_ia.tool_calls:
        print("\n--- 1era Respuesta del modelo ---")
        print("-"*30)
        print(f"""\t->1era devolución del modelo : 
                            \t{message_ia}""")
        print(f"\n\t->Conclusión: Modelo decide usar herramientas")
        messages.append(message_ia)

        for tool_call in message_ia.tool_calls:
            function_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            print(f"\n--- Ejecución de la función --------")
            print("-"*30)
            print(
                f"\n\t -> El modelo pide ejecutar:  {function_name}({arguments})")
            result = execute_tool(function_name, arguments)
            print(f"\t-> Resultado de la función ejecutada: {result}")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })

            print("\n--- 2da Llamada al modelo ---")
            print("-"*30)
            print(f"\n-> Datos enviados al modelo : {messages}")

        final_response = call_ai_tools(messages, 0.1, "text", TOOLS)

    else:
        final_response = message_ia

    print("\n--- Respuesta final del modelo ---")
    print("-"*30)
    print(f"\nMessage IA: {final_response.content}")

    return final_response.content
