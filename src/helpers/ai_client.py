from dotenv import load_dotenv

from openai import OpenAI, omit

load_dotenv()

client = OpenAI()


def call_ai(messages: list, temperature: float = 0.1, response_format: str = "text") -> str:
    """Función que crea y ejecutar el cliente"""
    response = client.chat.completions.create(
        model="gpt-6-luna",
        messages=messages,
        temperature=temperature,
        response_format={"type": {response_format}}
    )

    return response.choices[0].message.content


def call_ai_tools(messages: list, temperature: float = 0.1, response_format: str = "text", tools: list = omit, tool_choice: str = omit, reasoning_effort: str = "none") -> str:
    """Función que crea y ejecutar el cliente"""
    response = client.chat.completions.create(
        model="gpt-6-luna",
        messages=messages,
        temperature=temperature,
        response_format={"type": response_format},
        tools=tools,
        tool_choice=tool_choice,
        reasoning_effort=reasoning_effort
    )

    return response.choices[0].message
